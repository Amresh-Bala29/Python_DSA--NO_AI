#Different Import Statements
import math1 as m
#Adding Strings to the path of Modules --> strings is below modules in the explorer
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from Strings import String_Methods as str


# Tests

# x = 5 +5 ;print(x)
print(m.subtract(3,-1))

