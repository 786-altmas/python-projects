def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("please enter the value in numbers!! ")

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("please enter the value in numbers!! ")


num_people = get_int(" enter the number of people : ")

names = []

for i in range(num_people):
    name = input("enter name : ")
    names.append(name)

bill = get_float("enter total bill: ")

share = round(bill/num_people, 2)


def contry():
    for item in names:
        print(f"{item} owes rs{share}")

print(f"\n\nsince total bill is {bill}\n")
print(f"\n\nsplitting the bill....\n\n")
print("*"*50,"\n\n")

contry()


print("\n\n")

print("*"*50)