Work_List=[]
def Show_Work():
    for index, Show in enumerate(Work_List):
        print(f"{index+1}.{Show}")
def New_Work():
    print("enter the new Job")
    Input=input()
    Work_List.append(Input)
def Delete_Work():
    while True:
        try:
            Num = (int(input()))-1
            print(f"{Work_List[Num]} has been deleted")
            del Work_List[Num]
            break
        except ValueError:
            print("pls Enter Number")
            continue
        except IndexError:
            print("This Num not In List")
            continue
def Save_Data():
    with open("WorkList.txt", "w") as file:
        for Show in Work_List:
            file.write(f"{Show}\n")
def Check_Data():
    try:
        with open("WorkList.txt","r") as file:
            for line in file:
                Work_List.append(line.strip())
    except FileNotFoundError:
        print("do not exist")


Check_Data()
while True :
    print("1.ShowWork\n2.NewWork\n3.Delete Work\n4.Exit")
    Input=input()
    
    if Input=="1":
        Show_Work()
    elif Input=="2":
        New_Work()
    elif Input=="3":
        Show_Work()
        print("Enter The Number")
        Delete_Work()
    elif Input=='4':
        Save_Data()
        print("tnx bye")
        break
    else:continue
