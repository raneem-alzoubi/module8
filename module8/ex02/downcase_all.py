#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe
import sys

def downcase_it(string):
    return string.lower()

if len(sys.argv) == 1:
    print("none")
else:
    for arg in sys.argv[1:]:
        print(downcase_it(arg))