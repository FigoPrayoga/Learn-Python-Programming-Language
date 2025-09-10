# a = 10, a is a variable with a value of 10

# data type: Unit number (integer), no commas allowed
data_integer = 1
print("data : ", data_integer, ", type : ", type(data_integer))

# data type: Number with comma (float)
data_float = 1.5
print("data : ", data_float, ", type : ", type(data_float))

# data type: a collection of characters (string), must be enclosed in single quotes / double quotes
data_string = "Figo"
print("data : ", data_string, ", type : ", type(data_string))

# data type: binary true / false (boolean), starting with a capital letter
data_bool = True
print("data : ", data_bool, ", type : ", type(data_bool))

# custom data types

# complex numbers
data_complex = complex(5,6)
print("data : ", data_complex, ", type : ", type(data_complex))

# data types of C language

from ctypes import c_double

data_c_double = c_double(10.5)
print("data : ", data_c_double, ", type : ", type(data_c_double))