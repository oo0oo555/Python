######## string #######
string = "Hello, World!"
print(string[0:4])#     prints "Hell"
print(string[6:11])#    prints " Worl"
print(string[::-1])#     prints "!dlroW ,olleH"
print(string[-1::-1])#    prints "HELLO, WORLD!"
print(string[-1:0:-1])#   prints "!dlroW ,olle"
print(string[-1:-6:-1],sep="--",end="\n\n")#  prints "!dlro"    
print(string[0:5],string[7:12],sep="--",end="\n\n")# prints "Hello--World"



######## 类型转换 ########
num = 123
print(type(num))# prints <class 'int'>
num_str = str(num)
print(type(num_str))# prints <class 'str'>
num_float = float(num)
print(type(num_float))# prints <class 'float'>
num_list = list(str(num))
print(type(num_list))# prints <class 'list'>
print(num_list)# prints ['1', '2', '3']
num_tuple = tuple(str(num))
print(type(num_tuple))# prints <class 'tuple'>
print(num_tuple)# prints ('1', '2', '3')                
num_set = set(str(num))
print(type(num_set))# prints <class 'set'>
print(num_set)# prints {'1', '2', '3'}
num_dict = dict.fromkeys(str(num), 0)
print(type(num_dict))# prints <class 'dict'>
print(num_dict)# prints {'1': 0, '2': 0, '3': 0}    


######## 字符串格式化 ########
name = "John"
age = 36    
print("My name is %s and I am %d years old." % (name, age))# prints "My name is John and I am 36 years old."
print("My name is {} and I am {} years old.".format(name, age))# prints "My name is John and I am 36 years old."
print(f"My name is {name} and I am {age} years old.")# prints "My name is John and I am 36 years old."  
print("My name is {0} and I am {1} years old.".format(name, age))# prints "My name is John and I am 36 years old."
print("My name is {name} and I am {age} years old.".format(name=name, age=age))# prints "My name is John and I am 36 years old."  
print("My name is {name} and I am {age} years old.".format(**{"name": name, "age": age}))# prints "My name is John and I am 36 years old."  
print("My name is {name} and I am {age} years old.".format_map({"name": name, "age": age}))# prints "My name is John and I am 36 years old." 
print("My name is {0} and I am {1} years old."  .format(*[name, age]))# prints "My name is John and I am 36 years old."  
print("My name is {name} and I am {age} years old."  .format_map(locals()))# prints "My name is John and I am 36 years old."                                    
######## 元组 ########
tuple = (1, 2, 3, 4, 5)             
print(tuple[0])# prints 1       
print(tuple[1:3])# prints (2, 3)            
print(tuple[::-1])# prints (5, 4, 3, 2, 1)          
print(len(tuple))# prints 5
print(tuple + (6, 7, 8))# prints (1, 2 , 3, 4, 5, 6, 7, 8)
print(tuple * 2)# prints (1, 2, 3, 4, 5, 1, 2, 3, 4, 5)
print(tuple.count(1))# prints 1
print(tuple.index(2))# prints 1
print(tuple[1:3] == (2, 3))# prints True
# tuple[0] = 10# TypeError: 'tuple' object does not support item assignment
a, b, c, d, e = tuple
print(a, b, c, d, e)# prints 1 2 3 4 5  

