# 1) მომხმარებელს შემოაყვანინეთ თავისი ასაკი, შემდგომ შეამოწმეთ, თუ მისი ასაკი 18 - ია ან მეტი
# - გამოიტანეთ ტერმინალში "You are adult", ყველა სხვა შემთხვევაში - "Your are not adult"

# age = int(input("age"))

# if age >= 18:
#     print("you are an adult")
# else:
#     print("die")


# 2) მომხმარებელს შემოაყვანინეთ 2 რიცხვი, შემდგომ შეამოწმეთ, თუ ორივე რიცხვი არის დადებითი,
# მაშინ ტერმინალში გამოიტანეთ "ორივე რიცხვი დადებითია", თუ მარტო ერთი რიცხვი არის დადებითი - 
# "მარტო ერთი რიცხვია დადებითი" 
# და თუ არცერთი არ არის დადებითი - "არცერთი რიცხვი არ არის დადებითი"

# num1 = int(input("1"))
# num2 = int(input("2"))

# if num1 >= 0 and num2 >= 0:
#     print("both are positive")

# if num1 >= 0 and num2 < 0 or num1 < 0 and num2 >= 0:
#     print("erti")

# if num1 < 0 and num2 < 0:
#     print("arc erti")

# 3) მომხმარებელს შემოაყვანინეთ 10 რიცხვი (while - ით ან for - ით), 
# შემდგომ თითოეული რიცხვი უნდა შეამოწმოთ, თუ რიცხვი ლუწია და დადებითი - 
# ტერმინალში გამოიტანეთ "რიცხვი დადებითია და ლუწი", თუ რიცხვი დადებითია ან ლუწი 
# - "რიცხვი დადებითია ან ლუწი" და თუ რიცხვი არც დადებითია და არც ლუწი - "რიცხვი არც "
# "დადებითია და არც ლუწი"

arr = []

for i in range(10):
    arr.append(int(input("koshka")))

for i in range(10):
    num = arr[i]

    if num > 0 and num % 2 == 0:
        print("dadebitia da luwic")
        
    
    if num > 0 or num % 2 == 0:
        print("dadebitia an luwi")
        
 
    if num < 0 and num % 2 != 0:
        print("arc dadebiti arc luwi")
        