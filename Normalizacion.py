# Módulo de Normalización y Estandarización

low, high = 100, 200

price = 150

print((price-low) / (high-low))

print("\n" + "=" * 50)

xs = [20, 25, 40]
lo, hi = min(xs), max(xs)
print([((x - lo) / (hi - lo)) for x in xs])

print("\n" + "=" * 50)

scores = [4, 4, 4]                          #[0,1,2]
low, high = min(scores), max(scores)        # low = 4, High = 4
#print((scores[0] - low) / (high - low))     #(0-4)/(4-4)

print("\n" + "=" * 50)

#values=[]
#low, high = min(values), max(values)
#if low == values:
#    print[0.0] * len(values)

print("\n" + "=" * 50)

def min_max_scale(values):
    bajo, alto = min(values), max(values)
    if not values: return []
    if bajo == alto:
        return [0.0] * len(values)
    else:
        return [(value-bajo)/(alto-bajo) for value in values]
    
print(min_max_scale([10, 20, 30]))