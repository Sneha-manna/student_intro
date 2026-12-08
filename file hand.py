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
