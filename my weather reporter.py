city = input("Enter the city name: ")

temp = float(input("Enter today's temperature in C: "))

if temp > 35:
    print(" Warning:It's a very hot day toady")


if temp > 25:
    print("great day to go outside")
else:
    print("Grab a jacket before you go out!")



if temp > 35:print("Weather:Scorching Hot")
elif temp > 25: print("Weather:Warm and Sunny")
elif temp > 15: print("Weather:Cool and Breezy")
else: print("Weather:Cold -stay warm!")

import datetime
import calendar

now = datetime.datetime.now()
print("City:", city)
print("time now:", now)

print(calendar.calendar(now.year))