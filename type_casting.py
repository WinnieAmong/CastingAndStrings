# Practice Questionas 1

# 1. What is the type of the result when you add an integer 7 to a float 2.3?
num = 7
num1 = num + 2.3
print( num1,type(num1)) #float


# 2. Try this code and predict the output:
x = 4
y = 5.0
z = x + y
print(z, type(z)) # float


# practice question 2
# 1. Convert the string "250" into an integer and subtract 50. What is the result?
x = "250"
y = int(x)
print( y,y - 50) #200


# 2. What happens if you try int("hello")? Explain.

# invalis literal wit base 10 meaning the word hello doesnt have a base 10
# The string "hello" does not represent a numerical value, and therefore, Python cannot perform the conversion.


# Practice Questions 3
# 1. Convert the integer 12 to a float and multiply by 3.5. What is the result?
num_int = 12
num_float = float(num_int)
print(num_float, type(num_float * 3.5)) #float


# 2. Convert 0 to a float. What is the type and value?
num = 0
num_float = float(num)
print(num_float,type(num_float))


# Practice Questions 4
# 1. Convert 7.89 into an integer. What is the result?
x = 7.89
y = int(x)
print(int(x)) #7


# 2. If x = 12.0, convert it to int. Does the value change?
x = 12.0
y = int(x)
print(int(x)) #12


# Practice Questions 5
# 1. Convert the integer 100 to a string and concatenate it with " apples".
x = 100
y = str(x) + "apples"
print(str(x) + " " + "apples") #100 apples


# 2. What is the result of:
num = 45
print("Number: " + str(num)) #Number 45

# Practice Questions 6
# 1. Convert "7.2" to a float and add 2.8. What is the result?
num = "7.2"
num1 = float(num)
print(num1, type(num1)) #7.2 float


# 2. Convert "10" to float and multiply by 3. What is the output?

p = "10"
y = float(p)
print(y * 3) #30.0

# Practice Questions 7
# 1. What is the boolean value of [] and [0]?

print(bool([])) #False
print(bool([0])) #True

# 2. Predict the result:
x = ""
y = bool(x)
print(y) #false

# 3. Convert 5 to boolean. What is the result?
print(bool(5))# true


# Practice Questions 8
# 1. Using the table, convert 3.7 to integer and float. Show types.
y = 3.7
x = int(y)
f = float(y)

print(x, type(x)) # 3 
print(f, type(f)) # 3.7

# 2. Convert "0" to boolean. What is the result?
bool("0")
print(bool("0")) #True

# 3. Convert False to integer and float. Show outputs.
x = int(False)
f = float(False)

print(x) #0
print(f)#0.0
