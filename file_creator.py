name = input ("What's your name? \n")
color = input ("What's your favorite color? \n")
with open ('example.txt', 'w') as file:
    file.write(f"{name} created this file. ")
with open ('example.txt','a') as file:
    file.write(f" The file is in {color} color ")   
