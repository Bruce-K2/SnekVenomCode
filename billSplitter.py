running_total = 0

num_of_friends = 4

appetizers = 33453.89
main_courses = 51234.34
desserts = 32349.39
drinks = 66574.11

running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')

running_total += tip
print(f'Total with tip: {running_total:.2f}')

final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')

each_pays = round(final_bill, 2)
print(f"Each person pays: {each_pays:.2f}")

