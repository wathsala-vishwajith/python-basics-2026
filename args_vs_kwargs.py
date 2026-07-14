# https://youtu.be/xQ1Z2JWkn6g?si=LKO0t2nMUi8qXVhb

# args

def display(*args):
    print(args)

display(1, 2, 3) #prints (1, 2, 3)
display(['Bob', 'Alice', 'Eve'], True, None) #prints (['Bob', 'Alice', 'Eve'], True, None)

def print_all(*elements): # we do not need to name it args, any name can be used, but args is a convention
    for element in elements:
        print(element)

print_all(1, 2, 3) #prints 1 2 3

def add_numbers(tag:str, *numbers:int) -> int:
    print(f"{tag}: {sum(numbers)}")

add_numbers("Profit", 1, 2, 3, 4, 5) #prints "Profit: 15"

def add_numbers_with_keyword(*numbers:int,tag:str) -> int: #will have to use keyword argument for tag, since it is after *numbers
    print(f"{tag}: {sum(numbers)}")


add_numbers_with_keyword(1, 2, 3, 4, 5, tag="Profit") #prints "Profit: 15" #notice the tag argument is passed as a keyword argument, since it is after *numbers


# kwargs
# turn variable length keyword arguments into a dictionary
def display(**kwargs):
    print(kwargs)

display(name="Alice", age=30, city="New York") #prints {'name': 'Alice', 'age': 30, 'city': 'New York'}


def print_all(**elements:float): # we do not need to name it kwargs, any name can be used, but kwargs is a convention
    #also note that type hinting is used to indicate that the values of the keyword arguments should be of type float
    # the keys should be of type str,
    # and the values should be of type float.
    for key, value in elements.items():
        print(f"{key}: {value}")

print_all(price=19.99, quantity=5, discount=0.1) #prints price: 19.99 quantity: 5 discount: 0.1


#args and kwargs can be used together in a function definition, but args must come before kwargs.

def display(tag:str, *args:int, **kwargs:float) -> None:
    print(f"{tag}:")
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


display("Data", 1, 2, 3, price=19.99, quantity=5, discount=0.1) #prints Data: Positional arguments: (1, 2, 3) Keyword arguments: {'price': 19.99, 'quantity': 5, 'discount': 0.1}


names:list[str] = ["Alice", "Bob", "Charlie"]
#unpacking a list into positional arguments using * operator
print(*names,sep=", ") #prints Alice, Bob, Charlie