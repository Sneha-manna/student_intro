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
def outer():
    mass="Hello, this is the outer function."
    def inner():
        print(mass)
    inner()
outer()    