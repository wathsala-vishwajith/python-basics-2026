s1 = 'Hello, World!, {0}'
s2 = s1.format('Python')
print(s2) #prints Hello, World!, Python

s3 = 'Hello, World!, {}'
s4 = s3.format('Python')
print(s4) #prints Hello, World!, Python

s5 = 'Hello, World!, {name}'
s6 = s5.format(name='Python')
print(s6) #prints Hello, World!, Python

s7 = 'Hello, World!, {0}, {1}'
s8 = s7.format('Python', 'Java')
print(s8) #prints Hello, World!, Python, Java

s9 = 'Hello, World!, {}, {}'
s10 = s9.format('Python', 'Java')
print(s10) #prints Hello, World!, Python, Java

obj1 = type('MyClass', (object,), {'name': 'Python', 'version': '3.9'})() #creating an object of a class with name and version attributes
s11 = 'Hello, World!, {0.name}, {0.version}'
s12 = s11.format(obj1)
print(s12) #prints Hello, World!, Python, 3.9

class MyClass:
    def __init__(self, name:str, version:str) -> None:
        self.name = name
        self.version = version

    def __str__(self) -> str:
        return f"MyClassStr(name={self.name}, version={self.version})"

    def __repr__(self) -> str:
        return f"MyClassRepr(name={self.name}, version={self.version})"

    def __ascii__(self) -> str:
        return f"MyClassAscii(name={self.name}, version={self.version})"

obj2 = MyClass('Python', '3.9')
s13 = 'Hello, World!, {0.name}, {0.version}'
s14 = s13.format(obj2)
print(s14) #prints Hello, World!, Python, 3.9

s15 = f"{obj2!s}" #calls __str__ method of obj2
print(s15) #prints Hello, World!, MyClassStr(name=Python, version=3.9)

s16 = f"{obj2!r}" #calls __repr__ method of obj2
print(s16) #prints Hello, World!, MyClassRepr(name=Python, version=3.9)

s17 = f"{obj2!a}" #calls __ascii__ method of obj2
print(s17) #prints Hello, World!, MyClassAscii(name=Python, version=3.9)

## Examples from the docs
s18 = "repr() shows quotes: {!r}; str() doesn't: {!s}".format('test1', 'test2')
print(s18)


print('{:<30}'.format('left aligned'))
print('{:>30}'.format('right aligned'))
print('{:^30}'.format('centered'))
print('{:*^30}'.format('centered'))  # use '*' as a fill char


print('{:+f}; {:+f}'.format(3.14, -3.14))  # show it always
print('{: f}; {: f}'.format(3.14, -3.14))  # show a space for positive numbers
print('{:-f}; {:-f}'.format(3.14, -3.14))  # show only the minus -- same as '{:f}; {:f}')

# format also supports binary numbers
print("int: {0:d};  hex: {0:x};  oct: {0:o};  bin: {0:b}".format(42))

# with 0x, 0o, or 0b as prefix:
print("int: {0:d};  hex: {0:#x};  oct: {0:#o};  bin: {0:#b}".format(42))

from string import Template
s = Template('$who likes $what')
print(s.substitute(who='tim', what='kung pao'))

d = dict(who='tim')
# print(Template('Give $who $100').substitute(d)) # ValueError: because $100 is taken as a placeholder. use $$100 
# print(Template('$who likes $what').substitute(d)) # KeyError: 'what' because 'what' is not in the dictionary d
print(Template('$who likes $what').safe_substitute(d)) # prints tim likes $what 