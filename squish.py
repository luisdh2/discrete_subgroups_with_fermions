"""
IMPORTS
"""
from binary_polynomials import get_angles
from collections import defaultdict
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import CXGate
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import InverseCancellation

# SET group: 'D27', 'D54', 'S108', 'S216', or 'S648'
# SET eig to True to get squish circuits for eigenvalues,
#         or False to get squish circuits for Euler angles
group = 'D27'
eig = True
num_qubits, angles = get_angles(group, eig)

def circuitrize(string):
    """
    Takes in a binary polynomial ('BinPol') in string form as in binary_polynomials.py.
    Returns a list of effective circuit instructions. There are three types:
    (1) (list of control qubits, control state) for MCX
    (2) (control qubit, target qubit) for CNOT
    (3) ([], '') for X gate
    """

    # BinPol separates each term with '\\'
    st = string.split(r'\\')
    # mcxs will be a list of tuples: (control qubit indices, control state)
    mcxs = []

    # Parse each term of BinPol. Generally, each term is an MCX surrounded by CNOTs.
    for k in range(len(st)):
        sp = st[k]

        # BinPol may contain factored terms like (x_1 + x_2) x_3,
        # which correspond to CNOTs.
        # oidxs and cidxs find string indices where the characters
        # are '(' or ')', respectively, to extract these factors.
        oidxs = [i for i,x in enumerate(sp) if x == '(']
        cidxs = [i for i,x in enumerate(sp) if x == ')']

        ctrl_state = ''
        mcx_ctrls, cnot_data = [], []
        for o,c in zip(oidxs,cidxs):
            paren = st[k][o:c+2] # string like '(x_1 + x_2)'
            info = []
            qlabel_idxs = [i for i,x in enumerate(paren) if x == '_']
            sp = sp.replace(paren, '') # remove paren from sp
            # '(1 + x_1 + x_2)' leads to |0>-control
            if paren[1]=='1':
                ctrl_state += '0'
            # '(x_1 + x_2)' leads to |1>-control
            else:
                ctrl_state += '1'
            # account for possible 'x_{10}' versus 'x_1'
            for i in qlabel_idxs:
                if paren[i+1]=='{':
                    info.append(int(paren[i+2:i+4])-1)
                else:
                    info.append(int(paren[i+1])-1)
            cnot_data.append(info)
            mcx_ctrls.append(info[-1])

        qlabel_idxs = [i for i,x in enumerate(sp) if x == '_']
        for i in qlabel_idxs:
            if sp[i+1]=='{':
                mcx_ctrls.append(int(sp[i+2:i+4])-1)
            else:
                mcx_ctrls.append(int(sp[i+1])-1)
            # bar{x}_1 is |0>-controlled
            if sp[i-1]=='}':
                ctrl_state += '0'
            # x_1 is |1>-controlled
            else:
                ctrl_state += '1'

        # Add CNOTs
        for ctrl_tar in cnot_data:
            mcxs.append(ctrl_tar)
        # Sort qubits and the control state for eventual circuit creation
        sorted_mcx_ctrls = sorted(mcx_ctrls)
        mapping = [mcx_ctrls.index(sorted_mcx_ctrls[i]) for i in range(len(mcx_ctrls))]
        ctrl_state = ''.join(ctrl_state[mapping[i]] for i in range(len(ctrl_state)))
        mcxs.append((sorted_mcx_ctrls, ctrl_state[::-1]))
        # Add CNOTs in reverse order
        for ctrl_tar in cnot_data[::-1]:
            mcxs.append(ctrl_tar)

    return mcxs

# Binary polynomials are translated to X, CX, and MCX gates.
qc = QuantumCircuit(num_qubits)
for binpoly, qidx in angles:
    for ctrl_qubits, ctrl_state_or_target in circuitrize(binpoly):
        if ctrl_qubits==[]:
            qc.x(qidx)
        elif isinstance(ctrl_state_or_target, str):
            qc.mcx(control_qubits=ctrl_qubits, target_qubit=qidx, ctrl_state=ctrl_state_or_target)
        else:
            qc.cx(control_qubit=ctrl_qubits, target_qubit=ctrl_state_or_target)

# Cancel any pairs of consecutive CNOTs.
pass_manager = PassManager(InverseCancellation([CXGate()]))
qc = pass_manager.run(qc)

# Print out dictionary of MCX gates, whose keys are number of controls,
# and values are number of MCX gates with that number of controls.
mcx_dict = defaultdict(int)
for dat in qc.data:
    num_ctrls = dat.operation.num_qubits-1
    if num_ctrls != 0:
        mcx_dict[num_ctrls] += 1
    else:
        continue
mcx_dict = {x: mcx_dict[x] for x in sorted(mcx_dict)}
print(mcx_dict)
# print(qc.count_ops())
