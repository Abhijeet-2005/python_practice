def sum_function(*args):
    output = 0 
    for i in args:
        output += i
    return output 

print(sum_function(3,4,5,6,7))