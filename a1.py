x=open("a2.py","x")# crates new file.py is python extension .txt is text extension
x=open("a2.py","w")# write the file deleting before data
x.write("we are fronted developer also")
x.close()
x=open("a2.py","r")#read the file
print(x.read())# eread full data
print(x.readline()) #read first line
print(x.readlines())#read  first two lines