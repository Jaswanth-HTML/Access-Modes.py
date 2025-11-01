ask = (input("write something to save it in a file: "))

file = open('AM.txt', 'w')
file.write(ask)
file.close()

file = open('AM.txt', 'r')
print("You have the text in a saved file called AM.txt")
print(f"AM.txt = {file.read()}")
file.close()

x = (input("choose a option below to control the file.\n1. write over the text.\n2. add text to the text."))

if x == "write over the text":
    y = (input("What do you want type over the text: "))
    file = open('AM.txt', 'w')
    file.write(y)
    file.close()

    file = open('AM.txt', 'r')
    print(f"AM.txt = {file.read()}")
    file.close()
elif x == "add text to the text":
    y = (input("What text do you want to add: "))
    file = open('AM.txt', 'a')
    file.write(y)
    file.close()

    file = open('AM.txt', 'r')
    print(f"AM.txt = {file.read()}")
    file.close()
else:
    print("Option invalid please try again :(")