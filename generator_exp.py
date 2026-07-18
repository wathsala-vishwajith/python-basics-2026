numbers:list[int] = []
for i in range(1, 6):
    numbers.append(i)   

print(numbers) #prints [1, 2, 3, 4, 5]

print([n for n in range(1, 6)]) #prints [1, 2, 3, 4, 5] #list comprehension

#Generator expression

from collections.abc import Generator,Iterable

# can have only one generator expression, not like in traditional generator functions
numbers_gen: Generator[int, None, None] = (n for n in range(1, 6)) #generator expression
print(next(numbers_gen)) #prints 1
print(next(numbers_gen)) #prints 2
print(next(numbers_gen)) #prints 3
print(numbers_gen.__next__()) #prints 4

#normal generator function
def generate_numbers() -> Generator[int, None, None]:
    for n in range(1, 6):
        yield n

# 1. Create a single generator instance
# can create multiple generator instances, each with its own state
# eg: numbers1 = generate_numbers()
# eg: numbers2 = generate_numbers()

numbers = generate_numbers()

print(next(numbers)) #prints 1
print(next(numbers)) #prints 2
print(next(numbers)) #prints 3
print(next(numbers)) #prints 4
