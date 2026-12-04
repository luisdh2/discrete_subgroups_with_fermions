// MC (AND-count) optimization of an XAG with mockturtle.
// Usage: xag_mc IN OUT [rounds=20]
//   IN : gate list (.gl, see below) or AIGER (.aig, e.g. from ABC)
//   OUT: gate list of the optimized XAG
// Gate-list format (literal = 2*id + complement; id 0 = const 0, ids 1..n = PIs, gates follow in topological order):
//   n m
//   AND a b | XOR a b      (one line per gate, id = n+1, n+2, ...)
//   O lit                  (m lines)
// Passes, iterated until the AND count stops improving:
//   cut_rewriting (functional and in-place compatibility-graph versions) with future::xag_minmc_resynthesis
//   (MC-optimum XAGs for all <=5-input spectral classes) and mc_cost; xag_constant_fanin_optimization;
//   xag_dont_cares_optimization (SDC); resubstitution_minmc_withDC; cleanup_dangling.
#include <mockturtle/algorithms/cleanup.hpp>
#include <mockturtle/algorithms/cut_rewriting.hpp>
#include <mockturtle/algorithms/node_resynthesis/xag_minmc2.hpp>
#include <mockturtle/algorithms/xag_optimization.hpp>
#include <mockturtle/algorithms/xag_resub_withDC.hpp>
#include <mockturtle/io/aiger_reader.hpp>
#include <mockturtle/networks/aig.hpp>
#include <mockturtle/networks/xag.hpp>
#include <mockturtle/properties/mccost.hpp>
#include <mockturtle/utils/cost_functions.hpp>
#include <mockturtle/views/topo_view.hpp>
#include <mockturtle/views/fanout_view.hpp>
#include <mockturtle/views/depth_view.hpp>
#include <lorina/aiger.hpp>
#include <chrono>
#include <fstream>
#include <iostream>
#include <sstream>

using namespace mockturtle;

static xag_network read_gl( std::string const& fn )
{
  std::ifstream in( fn );
  uint32_t n, m;
  in >> n >> m;
  xag_network x;
  std::vector<xag_network::signal> sig{ x.get_constant( false ) };
  for ( uint32_t i = 0; i < n; ++i ) sig.push_back( x.create_pi() );
  auto lit = [&]( uint32_t l ) { return sig.at( l >> 1 ) ^ bool( l & 1 ); };
  std::string op;
  uint32_t a, b;
  while ( in >> op )
  {
    if ( op == "O" ) { in >> a; x.create_po( lit( a ) ); continue; }
    in >> a >> b;
    sig.push_back( op == "AND" ? x.create_and( lit( a ), lit( b ) ) : x.create_xor( lit( a ), lit( b ) ) );
  }
  if ( x.num_pos() != m ) { std::cerr << "bad PO count\n"; std::exit( 1 ); }
  return x;
}

static void write_gl( xag_network const& x, std::string const& fn )
{
  std::ofstream out( fn );
  out << x.num_pis() << " " << x.num_pos() << "\n";
  node_map<uint32_t, xag_network> id( x );
  id[x.get_node( x.get_constant( false ) )] = 0;
  uint32_t k = 0;
  x.foreach_pi( [&]( auto n ) { id[n] = ++k; } );
  auto lit = [&]( xag_network::signal f ) { return 2 * id[x.get_node( f )] + ( x.is_complemented( f ) ? 1 : 0 ); };
  topo_view<xag_network>{ x }.foreach_gate( [&]( auto n ) {
    std::vector<uint32_t> fi;
    x.foreach_fanin( n, [&]( auto f ) { fi.push_back( lit( f ) ); } );
    id[n] = ++k;
    out << ( x.is_and( n ) ? "AND " : "XOR " ) << fi[0] << " " << fi[1] << "\n";
  } );
  x.foreach_po( [&]( auto f ) { out << "O " << lit( f ) << "\n"; } );
}

static uint32_t mc( xag_network const& x ) { return *multiplicative_complexity( x ); }

int main( int argc, char** argv )
{
  if ( argc < 3 ) { std::cerr << "usage: xag_mc IN OUT [rounds]\n"; return 1; }
  std::string in = argv[1];
  int rounds = argc > 3 ? std::atoi( argv[3] ) : 20;
  auto t0 = std::chrono::steady_clock::now();
  xag_network xag;
  if ( in.size() > 4 && in.substr( in.size() - 4 ) == ".aig" )
  {
    aig_network aig;
    if ( lorina::read_aiger( in, aiger_reader( aig ) ) != lorina::return_code::success ) { std::cerr << "aiger read failed\n"; return 1; }
    xag = cleanup_dangling<aig_network, xag_network>( aig );
  }
  else
    xag = read_gl( in );
  xag = cleanup_dangling( xag );
  uint32_t start = mc( xag );
  future::xag_minmc_resynthesis<xag_network> resyn;
  xag_network best = xag;
  int stall = 0;
  for ( int r = 0; r < rounds && stall < 3; ++r )
  {
    uint32_t before = mc( best );
    for ( bool zero_gain : { false, true } )
    {
      cut_rewriting_params ps;
      ps.cut_enumeration_ps.cut_size = 5;
      ps.cut_enumeration_ps.cut_limit = 12;
      ps.allow_zero_gain = zero_gain;
      xag = cut_rewriting<xag_network, decltype( resyn ), mc_cost<xag_network>>( xag, resyn, ps, nullptr );
      xag = cleanup_dangling( xag );
      cut_rewriting_with_compatibility_graph( xag, resyn, ps, nullptr, mc_cost<xag_network>() );
      xag = cleanup_dangling( xag );
      xag = xag_constant_fanin_optimization( xag );
      xag = xag_dont_cares_optimization( xag );
      xag = cleanup_dangling( xag );
      resubstitution_params rps;
      rps.max_pis = 10;
      rps.max_inserts = 2;
      {
        fanout_view<xag_network> fv{ xag };
        depth_view<fanout_view<xag_network>> rv{ fv };
        resubstitution_minmc_withDC( rv, rps );
      }
      xag = cleanup_dangling( xag );
      if ( mc( xag ) < mc( best ) || ( mc( xag ) == mc( best ) && xag.num_gates() < best.num_gates() ) ) best = xag;
    }
    stall = mc( best ) < before ? 0 : stall + 1;
  }
  write_gl( best, argv[2] );
  double secs = std::chrono::duration<double>( std::chrono::steady_clock::now() - t0 ).count();
  std::cout << "ands_in=" << start << " ands=" << mc( best ) << " xors=" << best.num_gates() - mc( best ) << " secs=" << secs << "\n";
}
