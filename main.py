######## string #######
string = "Hello, World!"
print(string[0:4])#     prints "Hell"
print(string[6:11])#    prints " Worl"
print(string[::-1])#     prints "!dlroW ,olleH"
print(string[-1::-1])#    prints "HELLO, WORLD!"
print(string[-1:0:-1])#   prints "!dlroW ,olle"
print(string[-1:-6:-1],sep="--",end="\n\n")#  prints "!dlro"    
print(string[0:5],string[7:12],sep="--",end="\n\n")# prints "Hello--World"
