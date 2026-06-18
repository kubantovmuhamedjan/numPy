import numpy as np

rng = np.random.default_rng()

# print(rng.integers(1,7, 3))
# print(rng.integers(1,7, (3,2)))
#
# print(rng.random(5))
# print(rng.random((3,3)))
# print(np.random.uniform(-1, 1, 3))
#
# print(rng.normal(0, 1, 5))  # орта=0, std=1, 5 сан
# print(rng.normal(170, 10, 5))  # орта=170, std=10 → бойлар

array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)

fruits = np.array(["apple", "orange", "banana"])
fruit = rng.choice(fruits)
print(fruit)