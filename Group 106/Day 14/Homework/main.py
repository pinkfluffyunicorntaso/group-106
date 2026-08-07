# # 2) მომხმარებელს შეაყვანინე სახელი და capitalize() ფუნქციის გამოყენებით გააკეთე ისე,
# #  რომ სახელი სწორად დაფორმატდეს.
# # მაგალითად: sABA → Saba

name = input("")
name.capitalize()

# # 3) მომხმარებელს შეაყვანინე რაიმე ტექსტი და upper() ფუნქციის გამოყენებით გადაიყვანე 
# # ყველა ასო დიდ ასოდ.
# # მაგალითად: hello world → HELLO WORLD

text = input("")
text.upper()

# # 4) მომხმარებელს შეაყვანინე რაიმე ტექსტი და lower() ფუნქციის გამოყენებით გადაიყვანე 
# # ყველა ასო პატარა ასოდ.
# # მაგალითად: PyThOn Is CoOl → python is cool

sentence = input()
sentence.lower()

# # 5) მომხმარებელს შეაყვანინე წინადადება და შემდეგ საძიებელი სიტყვა. find() ფუნქციის 
# # გამოყენებით იპოვე, რომელ პოზიციაზე იწყება ეს სიტყვა წინადადებაში. თუ სიტყვა არ მოიძებნა,
# #  დაბეჭდე შესაბამისი შეტყობინება.

shouldFind = input()
sentence = "ehlo"
if sentence.find(shouldFind) == -1:
    print("can't find")
else:
    print(sentence.find(shouldFind))