#Define a function:

def total_bill(bill_amount,tip_perc):
    total=bill_amount*(1+0.01*tip_perc)
    total=round(total,2)
    print(f"Please pay ${total}")
    return total

total_bill(150,20)

#Define a recursive function with a docstring

def seating_arrangement(guests):
    '''This is a recursive function to find the seating arrangement for guests'''

    if guests==0 or guests==1:
        return 1
    
    else:
        return guests*seating_arrangement(guests-1)

print(seating_arrangement.__doc__)

print("Seating arrangement for 1 guest",seating_arrangement(1))
print("Seating arrangement for 2 guests",seating_arrangement(2))
print("Seating arrangement for 3 guests",seating_arrangement(3))
print("Seating arrangement for 4 guests",seating_arrangement(4))
print("Seating arrangement for 5 guests",seating_arrangement(5))