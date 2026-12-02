
P_R = {True: 0.2, False: 0.8}
P_S_given_R = {True: 0.01, False: 0.4}
P_W_given_SR = {
    (True, True): 0.99,
    (False, True): 0.80,
    (True, False): 0.90,
    (False, False): 0.00
}

# Compute P(Rain = True | WetGrass = True) using Enumeration
def query_rain_given_wet():
    joint_true = 0
    joint_false = 0
    for s in [True, False]:
        # Rain = True
        p_s_r = P_S_given_R[True] if s else (1 - P_S_given_R[True])
        joint_true += P_R[True] * p_s_r * P_W_given_SR[(s, True)]
        
        # Rain = False
        p_s_nr = P_S_given_R[False] if s else (1 - P_S_given_R[False])
        joint_false += P_R[False] * p_s_nr * P_W_given_SR[(s, False)]

    return joint_true / (joint_true + joint_false)

print(f"P(Rain | WetGrass) = {query_rain_given_wet():.4f}")
