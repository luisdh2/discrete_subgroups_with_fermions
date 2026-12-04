#!/bin/sh
# build the mockturtle MC optimizer (header-only; no cmake needed)
M=${MOCKTURTLE:-$HOME/tools/mockturtle}; L=$M/lib
cd "$(dirname "$0")" && g++ -std=c++17 -O2 -w -I $M/include -I $L/kitty -I $L/lorina -I $L/fmt -I $L/parallel_hashmap \
  -I $L/percy -I $L/bill -I $L/rang -I $L/abcsat -I $L/abcesop -DFMT_HEADER_ONLY -DDISABLE_NAUTY xag_mc.cpp -o xag_mc
