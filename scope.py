'''x="hello sneha "
def greet():
    message = "Hello, welcome to the program!"
    print(message)
greet()   
print(x)
'''
'''count= 0
def add():
    global count
    count = count+1
add()
add()
add()
print(count)'''
'''score = 0
def update_score(p):
    global score
    score += p
    print("Score updated to:", score)
update_score(10)    
update_score(5)
print("Final score:", score)'''
'''def outer():
    mass="Hello, this is the outer function."
    def inner():
        print(mass)
    inner()
outer()    '''
# NONLOCAL VARIABLE
'''def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        print("Count inside inner function:", count)
    inner()
    inner()
    print("Count inside outer function:", count)
outer()'''
# NAMESPACE
'''x="global" 
def outer():
    x="enclosing"
    def inner():
        x="local"
        print(x)
    inner()
    print(x)
outer()
print(x)
print(len("python"))'''

'''n=1
def f():
    global n
    n+=1
f()
print(n)'''

'''y=5
def f():
    y=5
    print(y)
f()
print(y)'''

'''a=15
def f():
    #print(a)
    global a
    print(a)
f()'''

'''total=0
def add(n):
    global total
    total=total+n
    
    
add(5)
add(10)
print(total)'''

'''def outer():
    n=1
    def inner():
        nonlocal n 
        n=n*3
    inner()  
    inner()
    return n
print(outer())'''

a=5 
def f():
    a=10
    print(a)
f()
print(a)