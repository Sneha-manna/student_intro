'''f=open(r"C:\\Users\\C2\\OneDrive\\Documents\\vs code\\data.txt","r")
print(f.read())
f.close()'''

'''try:
    f = open("data.txt", "r")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("File not found!")'''
f = open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "r")
print(f.read())
f.close()
f = open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "r")
print(f.readline())
f.close()
f = open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "w")
f.write("Hello Sneha")
f.close()
name=input("Enter your name:")
age=int(input("Enter your age:"))

with open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "w") as f:
    f.write(f"Name: {name}\n")
    f.write(f"Age: {age}\n")
f = open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "r")
print(f.read())
f.close()    
f = open(r"C:\Users\C2\OneDrive\Documents\note2.txt", "r")

print(f.readline())

f.close()

# shallow copy 
import copy
original_list = [1, 2, 3, [4, 5]]
shallow_copied_list = copy.copy(original_list)
original_list[3][0] = 99
print("Original list:", original_list)
print("Shallow copied list:", shallow_copied_list)
# Deep Copy
import copy

original_list = [1, 2, 3, [4, 5]]

deep_copied_list = copy.deepcopy(original_list)

original_list[3][0] = 99

print("Original list:", original_list)
print("Deep copied list:", deep_copied_list)