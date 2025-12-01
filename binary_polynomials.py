# This is a supplementary file containing strings of binary polynomials.

def get_angles(group, eig):
    """
    Takes in a string (group) specifying SU(3) subgroup, and a boolean (eig)
    specifying whether to return binary polynomials for eigenvalues [True],
    or Euler angles [False].
    Returns a tuple: (# qubits needed to encode Euler angles, list of
                      tuples: (binary polynomial for Euler angle qubit, qubit
                               index in circuit) )
    """

    if group=='D27':

        t1_1 = (r'& = & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6)')

        t1_2 = r'x_5 \\ x_6'

        t2_1 = r'x_5 \\ x_6'

        t2_2 = (r'& = & (x_1 \oplus x_2) (x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & x_3 (1 \oplus x_5 \oplus x_6)')

        t3_1 = r'x_5 \\ x_6'

        t3_2 = (r'& = & x_1 x_4 (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6)')

        p2_1 = (r'& = & (1 \oplus x_3 \oplus x_4) x_6 \\'
        r'& \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6)')

        p2_2 = (r'& = & x_4 (x_5 \oplus x_6) \\'
        r'& \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6)')

        p2_3 = (r'& = & x_3 \\'
        r'& \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & x_4 x_5')

        p2_4 = (r'& = & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & \bar{x}_3 x_6 \\'
        r'& \oplus & \bar{x}_4 x_5')

        p4_1 = (r'& = & x_4 \\'
        r'& \oplus & x_3 x_6 \\'
        r'& \oplus & \bar{x}_1 x_4 x_6 \\'
        r'& \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6)')

        p4_2 = (r'& = & x_1 x_4 \bar{x}_5 \\'
        r'& \oplus & x_2 \bar{x}_4 (x_3 \oplus x_6) \\'
        r'& \oplus & (x_2 \oplus x_3) (x_5 \oplus x_6)')

        p4_3 = (r'& = & \bar{x}_3 (x_5 \oplus x_6) \\'
        r'& \oplus & \bar{x}_2 x_4 x_5 \\'
        r'& \oplus & \bar{x}_1 x_4 x_6 \\'
        r'& \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6)')

        p5_1 = (r'& = & x_1 x_4 \bar{x}_5 \\'
        r'& \oplus & (x_4 \oplus x_5) \\'
        r'& \oplus & x_2 (x_4 \oplus x_6) \\'
        r'& \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5')

        p5_2 = (r'& = & \bar{x}_2 \bar{x}_4 x_6 \\'
        r'& \oplus & x_4 x_5 \\'
        r'& \oplus & x_2 (x_3 \oplus x_5) \\'
        r'& \oplus & x_1 x_3 x_5 \\'
        r'& \oplus & x_1 x_4 x_6')

        p5_3 = (r'& = & \bar{x}_2 \bar{x}_4 x_6 \\'
        r'& \oplus & \bar{x}_1 x_6 \\'
        r'& \oplus & \bar{x}_2 (x_4 \oplus x_5) \\'
        r'& \oplus & (1 \oplus x_1 \oplus x_3) x_5')

        a_1 = (r'& = & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6)')

        a_2 = (r'& = & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \\'
        r'& \oplus & 1')

        if eig:
            num_qubits = 6+2
            angles = ((a_1,6), (a_2,7))
        else:
            num_qubits = 6+16
            angles = [(t1_1,6), (t1_2,7), (t2_1,8), (t2_2,9), (t3_1,10), (t3_2,11), (p2_1,12), (p2_2,13), (p2_3,14), (p2_4,15), (p4_1,16), (p4_2,17), (p4_3,18), (p5_1,19), (p5_2,20), (p5_3,21)]

    elif group=='D54':

        t1_1 = r'& = & x_7'

        t1_2 = r'''& = & \bar{x}_1 (1 \oplus x_2 \oplus x_3) \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7'''

        t2_1 = r'''& = & \bar{x}_1 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_2 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7'''

        t2_2 = r'''& = & \bar{x}_2 \bar{x}_3 x_5 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7'''

        t3_1 = r'& = & x_5 x_7'

        t3_2 = r'''& = & (1 \oplus x_1 \oplus x_2) (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_7 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7'''

        p2_1 = r'''& = & x_3 \bar{x}_6 x_7 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_7'''

        p2_2 = r'''& = & \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_4 x_5 x_7 \\
        & \oplus & x_1 x_4 x_6 x_7 \\
        & \oplus & x_2 x_3 x_6 x_7'''

        p2_3 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_2 x_5 x_7 \\
        & \oplus & x_1 \bar{x}_5 x_7 \\
        & \oplus & x_2 \bar{x}_6 x_7 \\
        & \oplus & x_1 x_3 \bar{x}_5 x_6 x_7 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_7'''

        p2_4 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_7 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7'''

        p2_5 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 \\
        & \oplus & (x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7'''

        p4_1 = r'& = & x_3 x_5 x_7'

        p4_2 = r'''& = & \bar{x}_2 x_3 \bar{x}_5 x_7 \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \\
        & \oplus & (x_1 \oplus x_6) x_4 x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 x_7 \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7'''

        p4_3 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_5 x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_3) x_6 x_7 \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (x_4 \oplus x_5) \bar{x}_6 x_7'''

        p4_4 = r'''& = & \bar{x}_3 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_3 \bar{x}_4 \bar{x}_6 x_7 \\
        & \oplus & x_2 x_4 x_5 x_7'''

        p4_5 = r'''& = & \bar{x}_1 \bar{x}_3 x_6 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7 \\
        & \oplus & (x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \\
        & \oplus & x_1 \bar{x}_4 x_6 x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7'''

        p5_1 = r'''& = & \bar{x}_1 x_4 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_2 x_4 x_5 x_7 \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_1 x_3 x_5 x_7'''

        p5_2 = r'''& = & \bar{x}_2 x_3 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_7 \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7'''

        p5_3 = r'''& = & \bar{x}_2 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \\
        & \oplus & x_2 x_4 x_6 x_7'''

        p5_4 = r'''& = & \bar{x}_1 x_3 \bar{x}_6 x_7 \\
        & \oplus & x_4 \bar{x}_6 x_7 \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 \\
        & \oplus & x_2 x_3 x_6 x_7'''

        a_1 = r'& = & x_7'

        a_2 = r'''& = & x_1 \bar{x}_4 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_7 \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 \\
        & \oplus & x_2 x_4 x_6 x_7 \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 \\
        & \oplus & x_2 x_3 x_5 x_7'''

        a_3 = r'''& = & x_2 \bar{x}_3 \bar{x}_5 x_7 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 \\
        & \oplus & x_2 \bar{x}_4 x_5 x_7 \\
        & \oplus & x_1 x_3 x_6 x_7 \\
        & \oplus & x_1 x_4 x_5 x_7'''

        if eig:
            num_qubits = 7+3
            angles = [(a_1,7), (a_2,8), (a_3,9)]
        else:
            num_qubits = 7+20
            angles = [(t1_1,7), (t1_2,8), (t2_1,9), (t2_2,10), (t3_1,11), (t3_2,12), (p2_1,13), (p2_2,14), (p2_3,15), (p2_4,16), (p2_5,17), (p4_1,18), (p4_2,19), (p4_3,20), (p4_4,21), (p4_5,22), (p5_1,23), (p5_2,24), (p5_3,25), (p5_4,26)]

    elif group=='S108':

        t1_1 = r'''& = & \bar{x}_2 x_3 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8'''

        t1_2 = r'''& = & x_4 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_8 \\
        & \oplus & x_1 \bar{x}_4 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8'''

        t1_3 = r'''& = & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_8 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 x_3 x_5 x_8 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_1 x_3 x_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_3 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8'''

        t2_1 = r'''& = & x_4 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_8 \\
        & \oplus & x_1 \bar{x}_4 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8'''

        t2_2 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_4 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_5 x_8 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & (x_1 \oplus x_2) (1 \oplus x_4 \oplus x_7) x_6 x_8'''

        t2_3 = r'''& = & x_1 \bar{x}_3 (x_4 \oplus x_6) \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_2 x_3 \bar{x}_5 x_8 \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_1 x_3 x_5 x_8 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_8 \\
        & \oplus & x_2 x_4 x_5 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_2 x_6 x_7 x_8'''

        t3_1 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_4 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_5 x_8 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & (x_1 \oplus x_2) (1 \oplus x_4 \oplus x_7) x_6 x_8'''

        t3_2 = r'''& = & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_3 \bar{x}_4 \bar{x}_6 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 \\
        & \oplus & x_2 x_4 x_6 x_8'''

        t3_3 = r'''& = & (x_1 \oplus x_2) \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_7 x_8'''

        p2_1 = r'''& = & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 (1 \oplus x_4 \oplus x_7) x_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_4 x_6 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & x_1 x_3 x_5 x_8 \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_4 x_5 x_7 x_8 \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8'''

        p2_2 = r'''& = & x_3 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_3 \bar{x}_4 x_5 x_8 \\
        & \oplus & x_2 (x_3 \oplus x_4) x_6 x_7 x_8 \\
        & \oplus & x_2 x_4 x_6 x_8 \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 x_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_4 \bar{x}_5 \bar{x}_6 x_7 x_8'''

        p2_3 = r'''& = & \bar{x}_1 \bar{x}_4 x_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_2 x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 x_3 x_5 x_8 \\
        & \oplus & x_2 x_3 \bar{x}_5 x_8 \\
        & \oplus & x_2 x_4 \bar{x}_6 x_8 \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_8'''

        p2_4 = r'''& = & x_1 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_8 \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 x_8 \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_2 x_3 x_5 x_8 \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8'''

        p2_5 = r'''& = & \bar{x}_4 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_8 \\
        & \oplus & x_1 x_4 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_5 x_8 \\
        & \oplus & x_4 x_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 x_3 (x_5 \oplus x_6) x_7 x_8 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_6 x_7 x_8'''

        p4_1 = r'''& = & x_4 x_6 x_7 x_8 \\
        & \oplus & x_1 x_4 x_7 x_8 \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 x_8 \\
        & \oplus & x_2 x_4 x_6 x_8'''

        p4_2 = r'& = & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8'

        p4_3 = r'''& = & x_1 x_3 x_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_7 x_8'''

        p4_4 = r'''& = & x_1 x_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_3 x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_3 x_5 x_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 x_6 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8'''

        p4_5 = r'''& = & \bar{x}_1 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_6 \oplus x_7) x_8 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_4 x_5 x_8 \\
        & \oplus & (x_2 \oplus x_3) x_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 x_8'''

        p4_6 = r'''& = & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_4 x_5 x_8 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & x_2 (x_4 \oplus x_5) \bar{x}_7 x_8 \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8 \\
        & \oplus & x_1 x_3 x_6 x_7 x_8'''

        p5_1 = r'''& = & \bar{x}_1 \bar{x}_2 \bar{x}_3 x_6 x_8 \\
        & \oplus & x_2 x_3 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_4 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & (x_1 \oplus x_7) x_3 x_6 x_8'''

        p5_2 = r'''& = & x_1 x_4 \bar{x}_6 x_8 \\
        & \oplus & (x_2 \oplus x_4) x_6 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_7 x_8 \\
        & \oplus & (x_1 \oplus x_6) x_3 x_7 x_8 \\
        & \oplus & (1 \oplus x_2 \oplus x_3) x_5 x_8 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_1 (x_3 \oplus x_4) x_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_8'''

        p5_3 = r'''& = & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_4 \bar{x}_5 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & (1 \oplus x_1 \oplus x_6) \bar{x}_3 x_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 x_4 x_5 x_8 \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_8'''

        p5_4 = r'''& = & \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_8 \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_2 x_3 \bar{x}_5 \bar{x}_6 x_7 x_8'''

        a_1 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_5 (x_6 \oplus x_7) x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 (x_3 \oplus x_4) (x_5 \oplus x_6) x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_6 x_8 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8'''

        a_2 = r'''& = & \bar{x}_2 x_8 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \\
        & \oplus & (x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8'''

        if eig:
            num_qubits = 8+2
            angles = [(a_1,8), (a_2,9)]
        else:
            num_qubits = 8+24
            angles = [(t1_1,8), (t1_2,9), (t1_3,10), (t2_1,11), (t2_2,12), (t2_3,13), (t3_1,14), (t3_2,15), (t3_3,16), (p2_1,17), (p2_2,18), (p2_3,19), (p2_4,20), (p2_5,21), (p4_1,22), (p4_2,23), (p4_3,24), (p4_4,25), (p4_5,26), (p4_6,27), (p5_1,28), (p5_2,29), (p5_3,30), (p5_4,31)]

    elif group=='S216':

        t1_1 = r'''& = & \bar{x}_1 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 (x_4 \oplus x_7) \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_9 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_6 \oplus x_8) x_9'''
        
        t1_2 = r'''& = & \bar{x}_2 (x_3 \oplus x_4) x_9 \\
        & \oplus & x_2 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 (x_3 \oplus x_8) \bar{x}_6 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_2 (x_3 \oplus x_4) x_5 \bar{x}_7 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9'''

        t1_3 = r'''& = & (1 \oplus x_1 \oplus x_4) \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_8 x_9 \\
        & \oplus & (x_2 \oplus x_7) \bar{x}_3 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 (x_7 \oplus x_8) x_9 \\
        & \oplus & x_1 \bar{x}_3 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_5 x_9 \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9'''

        t2_1 = r'''& = & \bar{x}_2 (x_3 \oplus x_4) (x_5 \oplus x_6) x_9 \\
        & \oplus & x_2 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 (x_4 \oplus x_7) \bar{x}_6 x_8 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_4 x_5 x_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_5 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_5 x_9'''

        t2_2 = r'''& = & \bar{x}_1 (1 \oplus x_4 \oplus x_7) \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 (x_6 \oplus x_8) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9'''

        t2_3 = r'''& = & \bar{x}_2 (x_3 \oplus x_5) \bar{x}_7 x_9 \\
        & \oplus & (x_1 \oplus x_3) \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_4 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 x_3 (x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & x_2 \bar{x}_3 x_6 x_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & (x_2 \oplus x_4) x_6 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_4 x_6 \bar{x}_8 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 x_9 \\
        & \oplus & x_1 x_3 x_6 x_7 x_9'''

        t3_1 = r'''& = & \bar{x}_1 (1 \oplus x_4 \oplus x_7) \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 x_7 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_6 (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 (x_6 \oplus x_8) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9'''

        t3_2 = r'''& = & (1 \oplus x_1 \oplus x_6) \bar{x}_3 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_7) \bar{x}_4 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_9 \\
        & \oplus & (x_1 \oplus x_2) \bar{x}_3 x_6 x_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & x_2 x_3 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_8 x_9 \\
        & \oplus & x_1 (x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & x_2 x_4 x_6 \bar{x}_8 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_3 x_5 x_8 x_9'''

        t3_3 = r'''& = & \bar{x}_2 (x_3 \oplus x_4) x_6 (x_7 \oplus x_8) x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_6 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_4 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_8 x_9'''

        p2_1 = r'''& = & \bar{x}_1 (1 \oplus x_4 \oplus x_6) x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_8 x_9 \\
        & \oplus & x_1 \bar{x}_6 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_6 x_9 \\
        & \oplus & \bar{x}_3 \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_9 \\
        & \oplus & \bar{x}_2 x_4 (x_5 \oplus x_6) x_7 x_9 \\
        & \oplus & x_2 x_6 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_5 (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_4) \bar{x}_5 x_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_7) x_4 x_6 x_8 x_9 \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_7 x_9 \\
        & \oplus & x_2 x_4 (1 \oplus x_6 \oplus x_7) x_8 x_9 \\
        & \oplus & x_2 x_3 x_6 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_9'''

        p2_2 = r'''& = & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 (x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_8) \bar{x}_4 \bar{x}_5 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_4) x_6 x_9 \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_9 \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_9 \\
        & \oplus & x_4 x_6 \bar{x}_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7 x_8 x_9 \\
        & \oplus & x_2 x_4 x_6 (x_7 \oplus x_8) x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_4 x_5 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_8 x_9 \\
        & \oplus & (x_1 \oplus x_8) (1 \oplus x_3 \oplus x_4) x_6 x_7 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9'''

        p2_3 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_9 \\
        & \oplus & x_2 \bar{x}_4 (x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_6 \oplus x_8) x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_6 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (x_3 \oplus x_4) x_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_7) x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_8) \bar{x}_7 x_9 \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 (x_3 \oplus x_6) x_7 x_8 x_9'''

        p2_4 = r'''& = & x_3 \bar{x}_5 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_9 \\
        & \oplus & x_4 \bar{x}_5 x_9 \\
        & \oplus & x_1 x_3 \bar{x}_6 x_9 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_7 x_9 \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_9 \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_9 \\
        & \oplus & x_1 x_6 x_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 x_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 x_9'''

        p2_5 = r'''& = & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_9 \\
        & \oplus & x_1 x_3 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_9 \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_8) x_4 x_6 x_9 \\
        & \oplus & x_2 (1 \oplus x_4 \oplus x_8) x_6 x_9 \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 x_8 x_9 \\
        & \oplus & \bar{x}_2 (x_4 \oplus x_8) x_6 x_7 x_9 \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 x_9 \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_6 x_7 x_8 x_9'''

        p4_1 = r'''& = & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (x_4 \oplus x_8) x_5 x_9 \\
        & \oplus & x_2 \bar{x}_4 x_6 x_9 \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_3 (x_5 \oplus x_6) x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) x_5 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_1 x_3 x_5 x_7 x_8 x_9 \\
        & \oplus & x_1 x_4 x_6 (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 (x_7 \oplus x_8) x_9'''

        p4_2 = r'& = & x_1 x_3 x_5 \bar{x}_7 x_8 x_9'

        p4_3 = r'''& = & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 x_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 \\
        & \oplus & (x_1 \oplus x_3) \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 x_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9'''

        p4_4 = r'''& = & \bar{x}_2 x_4 \bar{x}_5 (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & (x_2 \oplus x_6) \bar{x}_4 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_4 \oplus x_6) x_7 x_9 \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_9 \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 x_9 \\
        & \oplus & x_2 x_4 x_6 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) x_6 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 x_7 x_8 x_9 \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_3 x_6 x_7 x_9 \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9'''

        p4_5 = r'''& = & (1 \oplus x_3 \oplus x_5) x_9 \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_8) x_6 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_9 \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_4 x_6 x_9 \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_8) \bar{x}_4 x_5 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 (1 \oplus x_7 \oplus x_8) x_9 \\
        & \oplus & x_2 \bar{x}_3 x_6 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 x_5 x_8 x_9 \\
        & \oplus & x_3 x_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 x_8 x_9 \\
        & \oplus & x_2 x_3 x_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 x_8 x_9'''

        p4_6 = r'''& = & \bar{x}_1 x_3 x_6 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_5 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 (x_6 \oplus x_8) x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_9 \\
        & \oplus & x_2 (x_4 \oplus x_7) x_6 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_4 x_6 x_8 x_9 \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) (x_7 \oplus x_8) x_9 \\
        & \oplus & x_1 \bar{x}_6 x_7 x_9 \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_8 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & (x_1 \oplus x_3) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9'''

        p5_1 = r'''& = & x_1 x_4 x_6 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_7) (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_1 x_3 x_5 x_8 x_9 \\
        & \oplus & x_2 (x_3 \oplus x_8) x_5 x_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_7 x_8 x_9'''

        p5_2 = r'''& = & \bar{x}_1 (x_3 \oplus x_4) \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_9 \\
        & \oplus & x_1 x_4 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_6 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_8 x_9 \\
        & \oplus & x_1 x_4 x_5 x_7 x_9 \\
        & \oplus & x_1 x_3 \bar{x}_5 x_7 x_8 x_9 \\
        & \oplus & (x_2 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_7 \bar{x}_8 x_9'''

        p5_3 = r'''& = & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_3 x_6 x_9 \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_6 \oplus x_7) x_9 \\
        & \oplus & x_2 x_4 x_6 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_7 x_9 \\
        & \oplus & x_1 x_3 \bar{x}_5 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 x_9 \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & (x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_7) x_9 \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 x_8 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (x_5 \oplus x_6) x_7 x_8 x_9 \\
        & \oplus & (x_1 \oplus x_7) x_4 x_6 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9'''

        p5_4 = r'''& = & \bar{x}_2 x_4 \bar{x}_5 x_9 \\
        & \oplus & x_3 \bar{x}_5 x_9 \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_9 \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (x_2 \oplus x_8) x_3 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_9 \\
        & \oplus & x_2 x_4 (x_5 \oplus x_7) x_9 \\
        & \oplus & x_4 x_5 \bar{x}_7 x_9 \\
        & \oplus & (x_2 \oplus x_5) x_3 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_1 x_3 x_6 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 \bar{x}_8 x_9 \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 x_9'''

        a_1 = r'''& = & \bar{x}_2 (x_3 \oplus x_7) \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_9 \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_8 x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 x_3 x_8 x_9 \\
        & \oplus & \bar{x}_2 x_4 (x_6 \oplus x_8) x_9'''

        a_2 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_6 x_7 x_9 \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_9 \\
        & \oplus & \bar{x}_2 x_3 x_5 x_9 \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_8 x_9 \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 x_9 \\
        & \oplus & \bar{x}_2 (x_3 \oplus x_4) x_6 x_8 x_9 \\
        & \oplus & (x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_7 x_9 \\
        & \oplus & \bar{x}_1 (1 \oplus x_4 \oplus x_6) \bar{x}_8 x_9'''

        if eig:
            num_qubits = 9+2
            angles = [(a_1,9), (a_2,10)]
        else:
            num_qubits = 9+24
            angles = [(t1_1,9), (t1_2,10), (t1_3,11), (t2_1,12), (t2_2,13), (t2_3,14), (t3_1,15), (t3_2,16), (t3_3,17), (p2_1,18), (p2_2,19), (p2_3,20), (p2_4,21), (p2_5,22), (p4_1,23), (p4_2,24), (p4_3,25), (p4_4,26), (p4_5,27), (p4_6,28), (p5_1,29), (p5_2,30), (p5_3,31), (p5_4,32)]

    elif group=='S648':

        t1_1 = r'''& = & \bar{x}_1 x_3 \bar{x}_5 (1 \oplus x_7 \oplus x_8) x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 (x_7 \oplus x_8) x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 (1 \oplus x_7 \oplus x_8) x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (x_3 \oplus x_4) \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 (1 \oplus x_7 \oplus x_9) x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 (x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 (x_7 \oplus x_8) x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_4 \oplus x_8) x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{10}'''
        
        t1_2 = r'''& = & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (x_3 \oplus x_6) \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 (x_7 \oplus x_8) x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 (x_{10} \oplus x_{11}) \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 (1 \oplus x_7 \oplus x_8) x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_7 \bar{x}_8 x_9 x_{11}'''

        t1_3 = r'''& = & \bar{x}_4 \bar{x}_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 x_6 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8 x_9 x_{11}'''

        t1_4 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & (x_1 \oplus x_6) \bar{x}_4 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_7 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 (1 \oplus x_7 \oplus x_8) x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_8 x_9 x_{10}'''

        t2_1 = r'''& = & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 x_9 x_{10}'''

        t2_2 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_6 x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_5 x_8 x_{11} \\
        & \oplus & \bar{x}_3 x_5 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_3 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 x_3 x_5 x_8 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10}'''

        t2_3 = r'''& = & \bar{x}_1 \bar{x}_3 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 x_8 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_8 \bar{x}_{11} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_8 \bar{x}_{10} \\
        & \oplus & x_2 x_3 x_6 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 \bar{x}_9 x_{11}'''

        t2_4 = r'''& = & x_1 \bar{x}_4 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11}'''

        t2_5 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 \bar{x}_8 x_9 x_{11}'''

        t3_1 = r'''& = & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_8 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_6 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11}'''

        t3_2 = r'''& = & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_3 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11}'''

        t3_3 = r'''& = & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_{11} \\
        & \oplus & x_4 x_5 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 \bar{x}_9 \bar{x}_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 \bar{x}_9 \bar{x}_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{10}'''

        t3_4 = r'''& = & \bar{x}_2 x_4 \bar{x}_6 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_9 \bar{x}_{11} \\
        & \oplus & x_2 x_4 x_6 x_9 \bar{x}_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_7 x_8 \bar{x}_9 x_{11}'''

        p2_1 = r'''& = & \bar{x}_4 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_4 x_5 x_8 x_{11} \\
        & \oplus & \bar{x}_4 x_5 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_8 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_8 x_9 \bar{x}_{10} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_8 x_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8 x_9 x_{11}'''

        p2_2 = r'''& = & \bar{x}_4 \bar{x}_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 x_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_8 x_9 x_{10}'''

        p2_3 = r'''& = & \bar{x}_2 \bar{x}_3 x_6 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_7 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_9 x_{10}'''

        p2_4 = r'''& = & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_{10} \\
        & \oplus & \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 \bar{x}_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_7 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11}'''

        p2_5 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_{10} \\
        & \oplus & x_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 x_{11} \\
        & \oplus & x_3 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 x_9 \bar{x}_{10} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_{11} \\
        & \oplus & (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 x_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 x_8 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11}'''

        p4_1 = r'''& = & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10}'''

        p4_2 = r'''& = & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10}'''

        p4_3 = r'''& = & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_9 \bar{x}_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_9 \bar{x}_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11}'''

        p4_4 = r'''& = & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11}'''

        p4_5 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_6 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{11}'''

        p4_6 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_4 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 x_{10} \\
        & \oplus & x_1 x_4 x_5 x_7 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_7 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_8 x_9 x_{11}'''

        p5_1 = r'''& = & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10}'''

        p5_2 = r'''& = & \bar{x}_1 x_4 x_6 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 x_{11} \\
        & \oplus & \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 x_8 x_9 x_{10}'''

        p5_3 = r'''& = & \bar{x}_1 \bar{x}_3 x_6 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_7 x_{11} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_8 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_5 x_7 \bar{x}_8 x_9 x_{11}'''

        p5_4 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_2 x_4 (1 \oplus x_5 \oplus x_6) x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 x_6 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_8 x_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10}'''

        p5_5 = r'''& = & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_4 x_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_7 x_9 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_7 x_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_5 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & x_2 x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10}'''

        a_1 = r'''& = & \bar{x}_1 \bar{x}_4 \bar{x}_6 x_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 x_7 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 x_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_8 x_9 \bar{x}_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_8 x_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 \bar{x}_8 x_9 \bar{x}_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11}'''

        a_2 = r'''& = & \bar{x}_2 \bar{x}_4 \bar{x}_5 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 x_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_7 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 x_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) x_5 x_9 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 x_7 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_9 \bar{x}_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10}'''

        a_3 = r'''& = & x_1 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_8 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_5 \bar{x}_7 x_{10} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_2 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_{11} \\
        & \oplus & x_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 x_7 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 \bar{x}_6 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 x_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & x_1 \bar{x}_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_5 \bar{x}_7 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 (1 \oplus x_5 \oplus x_6) x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_5 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_5 \bar{x}_7 \bar{x}_8 x_9 x_{11} \\
        & \oplus & x_1 x_3 x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_3 x_5 \bar{x}_7 x_8 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_4 x_5 x_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_4 \bar{x}_6 x_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & x_1 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 x_7 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 x_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10}'''

        a_4 = r'''& = & \bar{x}_2 x_5 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_5 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_5 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_4 \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_{10} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_8 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_5 x_7 x_{11} \\
        & \oplus & x_1 x_4 \bar{x}_5 x_7 x_{11} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{11} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 (1 \oplus x_5 \oplus x_6) \bar{x}_8 x_{11} \\
        & \oplus & x_2 x_4 x_6 x_{10} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_6 x_7 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 x_6 x_9 x_{11} \\
        & \oplus & x_1 \bar{x}_4 x_6 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_3 x_5 x_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 \bar{x}_5 \bar{x}_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 \bar{x}_3 x_5 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) (1 \oplus x_5 \oplus x_6) x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 \bar{x}_5 x_7 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_1 x_4 x_6 \bar{x}_8 x_{11} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 \bar{x}_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_3 x_5 \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_4 x_5 x_7 x_8 x_9 x_{11} \\
        & \oplus & x_1 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 x_6 \bar{x}_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 (1 \oplus x_5 \oplus x_6) \bar{x}_7 x_8 x_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 x_7 \bar{x}_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 x_7 \bar{x}_8 \bar{x}_9 x_{11}'''

        a_5 = r'''& = & \bar{x}_2 x_{10} \\
        & \oplus & x_2 \bar{x}_6 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 x_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 \bar{x}_3 \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 \bar{x}_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 \bar{x}_7 x_{11} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_5 \bar{x}_7 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 x_6 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_6 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_3 \bar{x}_5 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 \bar{x}_5 \bar{x}_7 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_5 \bar{x}_7 x_9 x_{11} \\
        & \oplus & x_2 \bar{x}_4 \bar{x}_5 x_8 x_{10} \\
        & \oplus & \bar{x}_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 \bar{x}_3 x_5 x_9 x_{10} \\
        & \oplus & x_1 x_4 x_6 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_6 x_8 x_{11} \\
        & \oplus & \bar{x}_1 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_6 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 \bar{x}_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 \bar{x}_9 \bar{x}_{11} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 \bar{x}_9 \bar{x}_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_4 \bar{x}_5 \bar{x}_7 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_4 \bar{x}_5 x_7 x_{10} \\
        & \oplus & \bar{x}_2 (1 \oplus x_3 \oplus x_4) \bar{x}_6 \bar{x}_7 \bar{x}_9 x_{11} \\
        & \oplus & \bar{x}_2 x_3 x_5 \bar{x}_7 \bar{x}_8 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_5 \bar{x}_8 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) \bar{x}_3 x_5 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & \bar{x}_2 x_4 x_6 x_8 \bar{x}_9 x_{11} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_4 x_6 \bar{x}_8 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & \bar{x}_1 x_4 x_5 x_8 \bar{x}_9 x_{11} \\
        & \oplus & x_2 x_3 x_6 x_7 x_{10} \\
        & \oplus & x_1 \bar{x}_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_2 x_3 x_6 x_8 x_9 x_{11} \\
        & \oplus & x_2 x_4 \bar{x}_6 x_7 \bar{x}_9 x_{10} \\
        & \oplus & x_1 \bar{x}_4 \bar{x}_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 (1 \oplus x_3 \oplus x_4) x_6 \bar{x}_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_4 (1 \oplus x_5 \oplus x_6) \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & (1 \oplus x_1 \oplus x_2) x_3 \bar{x}_6 x_7 x_8 x_9 x_{10} \\
        & \oplus & \bar{x}_1 x_3 x_6 \bar{x}_7 \bar{x}_8 \bar{x}_9 x_{10} \\
        & \oplus & x_2 x_3 \bar{x}_6 x_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_2 x_3 x_5 x_7 x_8 x_{10} \\
        & \oplus & x_1 x_4 x_5 \bar{x}_7 \bar{x}_8 x_9 x_{10} \\
        & \oplus & x_1 x_3 x_6 x_7 \bar{x}_8 \bar{x}_9 x_{10}'''

        if eig:
            num_qubits = 11+5
            angles = [(a_1,11), (a_2,12), (a_3,13), (a_4,14), (a_5,15)]
        else:
            num_qubits = 11+29
            angles = [(t1_1,11), (t1_2,12), (t1_3,13), (t1_4,14), (t2_1,15), (t2_2,16), (t2_3,17), (t2_4,18), (t2_5,19), (t3_1,20), (t3_2,21), (t3_3,22), (t3_4,23), (p2_1,24), (p2_2,25), (p2_3,26), (p2_4,27), (p2_5,28), (p4_1,29), (p4_2,30), (p4_3,31), (p4_4,32), (p4_5,33), (p4_6,34), (p5_1,35), (p5_2,36), (p5_3,37), (p5_4,38), (p5_5,39)]

    else:
        raise ValueError('Invalid group name given.')

    return num_qubits, angles
