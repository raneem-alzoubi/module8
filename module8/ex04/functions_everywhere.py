#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe
import sys

def shrink(string):
    print(string[:8])

def enlarge(string):
    while len(string) < 8:
        string += "Z"
    print(string)

if len(sys.argv) > 1:
    for parameter in sys.argv[1:]:
        if len(parameter) > 8:
            shrink(parameter)
        elif len(parameter) < 8:
            enlarge(parameter)
        else:
            print(parameter)
else:
    print("none")
