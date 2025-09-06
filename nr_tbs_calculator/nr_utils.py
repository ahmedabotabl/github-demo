# This file will contain the core logic for the TBS calculation.
import math

# 3GPP TS 38.214 Table 5.1.3.1-1: MCS index table 1 for PDSCH
MCS_TABLE_1 = {
    0: (2, 120), 1: (2, 157), 2: (2, 193), 3: (2, 251), 4: (2, 308),
    5: (2, 379), 6: (2, 449), 7: (2, 526), 8: (2, 602), 9: (2, 679),
    10: (4, 340), 11: (4, 378), 12: (4, 434), 13: (4, 490), 14: (4, 553),
    15: (4, 616), 16: (4, 658), 17: (6, 438), 18: (6, 466), 19: (6, 517),
    20: (6, 567), 21: (6, 616), 22: (6, 666), 23: (6, 719), 24: (6, 772),
    25: (6, 822), 26: (6, 873), 27: (6, 910), 28: (6, 948)
}

# 3GPP TS 38.214 Table 5.1.3.1-2: MCS index table 2 for PDSCH
MCS_TABLE_2 = {
    0: (2, 120), 1: (2, 193), 2: (2, 308), 3: (2, 449), 4: (2, 602),
    5: (4, 378), 6: (4, 434), 7: (4, 490), 8: (4, 553), 9: (4, 616),
    10: (4, 658), 11: (6, 466), 12: (6, 517), 13: (6, 567), 14: (6, 616),
    15: (6, 666), 16: (6, 719), 17: (6, 772), 18: (6, 822), 19: (6, 873),
    20: (8, 682.5), 21: (8, 711), 22: (8, 754), 23: (8, 797), 24: (8, 841),
    25: (8, 885), 26: (8, 916.5), 27: (8, 948)
}

# 3GPP TS 38.214 Table 5.1.3.1-3: MCS index table 3 for PDSCH
MCS_TABLE_3 = {
    0: (2, 30), 1: (2, 40), 2: (2, 50), 3: (2, 64), 4: (2, 78),
    5: (2, 99), 6: (2, 120), 7: (2, 157), 8: (2, 193), 9: (2, 251),
    10: (2, 308), 11: (2, 379), 12: (2, 449), 13: (2, 526), 14: (2, 602),
    15: (4, 340), 16: (4, 378), 17: (4, 434), 18: (4, 490), 19: (4, 553),
    20: (4, 616), 21: (6, 438), 22: (6, 466), 23: (6, 517), 24: (6, 567),
    25: (6, 616), 26: (6, 666), 27: (6, 719), 28: (6, 772)
}

# 3GPP TS 38.214 Table 5.1.3.2-1: TBS for Ninfo <= 3824
TBS_TABLE = [
    24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128, 136, 144,
    152, 160, 168, 176, 184, 192, 208, 224, 240, 256, 272, 288, 304, 320,
    336, 352, 368, 384, 408, 432, 456, 480, 504, 528, 552, 576, 608, 640,
    672, 704, 736, 768, 808, 848, 888, 928, 984, 1032, 1064, 1128, 1160,
    1192, 1224, 1256, 1288, 1320, 1352, 1416, 1480, 1544, 1608, 1672,
    1736, 1800, 1864, 1928, 2024, 2088, 2152, 2216, 2280, 2408, 2472,
    2536, 2600, 2664, 2728, 2792, 2856, 2976, 3104, 3240, 3368, 3496,
    3624, 3752, 3824
]

def get_mcs_params(mcs_index, mcs_table_num):
    """
    Get Modulation Order (Qm) and Code Rate (R) from MCS table.
    """
    if mcs_table_num == 1:
        table = MCS_TABLE_1
    elif mcs_table_num == 2:
        table = MCS_TABLE_2
    elif mcs_table_num == 3:
        table = MCS_TABLE_3
    else:
        raise ValueError("Invalid MCS table number")

    if mcs_index not in table:
        raise ValueError("Invalid MCS index")

    Qm, R_x_1024 = table[mcs_index]
    R = R_x_1024 / 1024.0
    return Qm, R

def calculate_tbs(n_prb, mcs_index, mcs_table_num, num_layers, overhead=0):
    """
    Calculates the Transport Block Size (TBS) for PDSCH and provides detailed
    information about the calculation, including modulation order, code rate,
    LDPC base graph, and code block segmentation.
    """
    # Step 1: Get Qm and R
    try:
        Qm, R = get_mcs_params(mcs_index, mcs_table_num)
    except ValueError as e:
        return {"error": str(e)}

    # Step 2: Calculate N_RE (Number of Resource Elements)
    N_RE_per_prb = 12 * 14 - overhead
    N_RE_prime = min(156, N_RE_per_prb)
    N_RE = N_RE_prime * n_prb

    # Step 3: Calculate N_info
    N_info = N_RE * R * Qm * num_layers

    # Step 4: Determine TBS
    if N_info <= 3824:
        valid_tbs = [t for t in TBS_TABLE if t <= N_info]
        if not valid_tbs:
            tbs = 0
        else:
            tbs = max(valid_tbs)
    else:
        n = max(0, math.floor(math.log2(N_info - 24)) - 5)
        N_info_prime = 2**n * round((N_info - 24) / (2**n))
        if R <= 0.25:
             C = math.ceil((N_info_prime + 24) / 3816)
             tbs = 8 * C * math.ceil((N_info_prime + 24) / (8 * C)) - 24
        elif N_info_prime > 8424:
            C = math.ceil((N_info_prime + 24) / 8424)
            tbs = 8 * C * math.ceil((N_info_prime + 24) / (8 * C)) - 24
        else:
            tbs = 8 * math.ceil((N_info_prime + 24) / 8) - 24

    # Step 5: Transport Block Segmentation
    B = tbs

    # Determine Base Graph
    if R <= 0.25 or (B <= 292 and R <= 0.67):
        base_graph = 'BG2'
        K_cb = 3840
    else:
        base_graph = 'BG1'
        K_cb = 8448

    if B <= 292:
        L = 16
        C = 1
    elif B > 3824:
        L = 24
    else:
        L = 16

    if B <= K_cb:
        C = 1
        num_cb = 1
        cb_sizes = {B + L: 1}
    else:
        C = math.ceil(B / (K_cb - L))
        B_prime = B + C * L
        num_cb = C

        K_prime = B_prime / C
        K_plus = math.ceil(K_prime)
        K_minus = math.floor(K_prime)

        C_plus = B_prime % C
        if C_plus == 0:
             C_plus = C
             C_minus = 0
             K_minus = K_plus
        else:
             C_minus = C - C_plus

        if C_minus == 0:
            cb_sizes = {K_plus: C_plus}
        else:
            cb_sizes = {K_plus: C_plus, K_minus: C_minus}

    return {
        "tbs": tbs,
        "Qm": Qm,
        "R": R,
        "base_graph": base_graph,
        "num_cb": num_cb,
        "cb_sizes": cb_sizes
    }
