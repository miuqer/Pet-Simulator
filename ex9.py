List=["milk","Egg","Kethcap"]
with open("shopping.txt","w") as file:
    for index, Show in enumerate(List):
        file.write(f"{index+1}.{Show}\n")
with open("shopping.txt","r") as file:
    read=file.read()
print(read)
