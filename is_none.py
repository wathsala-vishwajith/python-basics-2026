# why to use is keyword rather that using == when comparing with None
# https://youtu.be/jZz7U65vB_8?si=zig_11xg6OhsQdfk

# @zamf - youtube comment
#
# One has to understand that "is" and "==" have two totally different meanings.
# "is" is used for checking if two object alias each other (if they are two names referring to the same underlying object)
# "==" is used for comparison of the contents of the two objects regardless of what they refer to.

# Imagine if I have a mug and you have a mug.
# To ask "Is the mug you're holding my mug?" you can perform "mug_you_are_holding is my_mug"
# But if you want to ask if your mug and my mug are the same you can perform "your_mug == my_mug" and you can decide what makes two mugs equal. 
# Is it their shape? Or the print on the side? Or even the contents of the mug. Equality is much more flexible and defined by context. 
# Identity on the other hand is a rigidly-defined concept: is this thing a different way to refer to the other thing. Are both things aliases to each other.
# In the case of Python asking for equality comparison with "None" means asking if the contents of my object match the contents of "None". 
# Which doesn't make any sense, since "None" has no contents to compare.

class User:
    def __init__(self, username:str, role:str) -> None:
        self.username = username
        self.role = role

    def __eq__(self,value:object,/) -> bool:
       return True #oversimplified for demonstration purposes

user_selected: User|None = User("John", "Admin")
user_none: User|None = None

def is_user_none(user:User|None) -> None:
    if user is None: # identity comparison
        print("User is None")
    else:
        print(f"User is not None: {user.username}, {user.role}")

def is_user_equal_none(user:User|None) -> None:
    if user == None: # equality comparison
        print("User is None")
    else:
        print(f"User is not None: {user.username}, {user.role}")

is_user_none(user_selected) #prints "User is not None: John, Admin"
is_user_equal_none(user_selected) #prints "User is None" -> == returns true we are comparing the contents of the object with None, which is not what we want 
is_user_none(user_none) #prints "User is None"  
is_user_equal_none(user_none) #prints "User is None" 

#is more performance efficient to use is rather than == when comparing with None, since is checks for identity and does not require any method calls or comparisons of contents.