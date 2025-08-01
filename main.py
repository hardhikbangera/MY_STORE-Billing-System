name=input("enter the name of the bill: ")

def print_bill(items):
    bill_lines=[]
    bill_lines.append("="*40)
    bill_lines.append(" "*15+"MY_STORE")
    bill_lines.append("="*40)
    bill_lines.append(f'{"items":<20}{"price":>10}')
    total=0
    for item,price in items:
        bill_lines.append(f'{item:<20}{price:>10}')
        total+=price

    bill_lines.append("-"*40)
    bill_lines.append(f'{"TOTAL":<20}{total:>10}')
    bill_lines.append("="*40)
    return "\n".join(bill_lines)

list=[]
while True:
    item=input("enter the item name: ")
    if item=="none":
        break

    price=int(input("enter the price of item: "))
    list.append((item,price))
a=print_bill(list)
print(a)

with open(f"bill_{name}.txt","w") as f:
    f.write(a)

