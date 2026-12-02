from itertools import product

# Check if Knowledge Base (KB) entails Query (alpha)
# Example: KB = (P -> Q) and P; Query = Q
def implies(p, q):
    return (not p) or q

def entails():
    symbols = ['P', 'Q']
    for vals in product([False, True], repeat=len(symbols)):
        model = dict(zip(symbols, vals))
        kb = implies(model['P'], model['Q']) and model['P']
        query = model['Q']
        if kb and not query:
            return False
    return True

print("Does KB |= Q ?", entails())
