name = input("Enter driver name: ")
destination = str(input("Enter destination: "))
distance = float(input("Enter distance (km): "))
consumption = float(input("Enter fuel consumption (L/100km): "))
fuel_price = float(input("Enter fuel price (KZT/L): "))

litres_needed = distance * consumption / 100
fuel_cost = litres_needed * fuel_price

if distance < 100:
    category = "Short trip"
elif distance < 500:
    category = "Medium trip"
else:
    category = "Long trip"

print("=" * 30)
print("Driver :", name)
print("Destination :", destination.upper())
print("Distance :", distance, "km")
print("Fuel cost :", fuel_cost, "KZT")
print("Category: ", category)
print("=" * 30)
print("Cost breakdown:")

distance = int(distance)

for i in range(100, distance, 100):
    cost_so_far = (i / 100) * consumption * fuel_price
    print(i, "km", "-", cost_so_far, "KZT")

print("Destination uppercase :", destination.upper())
print("Destination lowercase :", destination.lower())
print("Length :", len(destination))
print("Letter 'a' count :", destination.lower().count('a'))

