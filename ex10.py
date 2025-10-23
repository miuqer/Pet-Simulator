person={
    "name":"ali",
    "age": 25,
    "job":"programer"
}
my_pc={
    "Cpu":"Core i5",
    "Ram":16,
    "Gpu":"RTX3060"
}
def show_my_pc():
    my_pc["Ram"]=32
    print(my_pc)
    print("My pc's Peice Name:")
    for peice_name,Iteme in my_pc.items():
        print(f"{peice_name} : {Iteme}")
show_my_pc()