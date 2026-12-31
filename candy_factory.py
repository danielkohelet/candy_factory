num_of_perlins = int(input("How many perlins ordered? "))

if num_of_perlins <= 0:
    exit("ERROR")
elif num_of_perlins > 10000:
    exit("The order is too big, call the to the customer service")

club_member = input("Are you a club member? ")
express_shipping = input("Are you interested in express shipping? ")
print()
huge_package = num_of_perlins // 48
mid_package = num_of_perlins % 48 // 12
small_package = num_of_perlins % 48 % 12 // 4
ind_perlins = num_of_perlins % 48 % 12 % 4

total_weight = huge_package*800 + mid_package*220 + small_package*80 + ind_perlins*18
weight_kg = total_weight // 1000
weight_gr = total_weight % 1000


if total_weight <= 5000:
    vehicle = "Bike"
elif 5000 < total_weight < 20000:
    vehicle = "Motorbike"
elif total_weight > 20000:
    vehicle = "Van"
 
original_total_price = huge_package * 120 + mid_package * 35 + small_package * 14 + ind_perlins * 4
if huge_package > 3:
    amount_discount = original_total_price * 0.9
else:
    amount_discount = original_total_price

if club_member == "yes" and amount_discount >= 200:
    club_discount = amount_discount - 15
else:
    club_discount = amount_discount

if express_shipping == "yes":
    if vehicle == "Van":
        ship_cost = 90
    else:
        ship_cost = 50
else:
    if club_discount >= 300:
        ship_cost = 0
    else:
        ship_cost = 25  

if ind_perlins > 0:
    print("Ind perlins might be spoile")

if huge_package > 0:
    print(f"Huge pack: {huge_package}")
if mid_package > 0:
    print(f"Mid pack: {mid_package}")
if small_package > 0:
    print(f"Small pack: {small_package}")
if ind_perlins > 0:
    print(f"Ind perlins: {ind_perlins}")

print(f"Weight: {weight_kg} KG, {weight_gr} GR\nVehicle: {vehicle}")
if club_discount == original_total_price:
    print(f"There is no discount the total price is: {original_total_price}")
else:
    print(f"Original price: {original_total_price}\nPrice after discount: {club_discount}")
print(f"Deliery cost: {ship_cost}")