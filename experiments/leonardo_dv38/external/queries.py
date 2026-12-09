# Identical 60 analytic parallel triangle motion queries as DV38 extension.py.
import random
rng=random.Random(382026)
for i in range(60):
    print(i,rng.randint(3010,60000),rng.randint(-50000,60000),rng.randint(-100000,100000),rng.randint(-100000,100000))
