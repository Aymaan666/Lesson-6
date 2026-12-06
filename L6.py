print("=== Smart School Daliy Planner ===")
print("Answer 3 quick questions and I will plan your day ")
day = input("What day is it?(Monday to Sunday):").strip().capitalize()
weather = input("What is the weather like?(Sunny, Rainy, Snowy, Cloudy):").strip().lower()
homework = input("Do you have homework to do?(Yes or No):").strip().lower()
print()
print(f"=== Your plan for {day} ===")
print("-")
if day in ("Saturday", "Sunday"):
    print("Day type: weekend enjoy your free time!")
elif day == "monday":
    print("Day type:  first day of the week. pack your weekly planner")
elif day == "friday":
    print("Day type:    last school day return library books")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type:   school day. pack your school bag")
else:
    print("Day type: Day not recognised. Please check the spelling.")

if weather == "rainy" or weather == "cloudy":
    print("Weather:   take an umbrella or raincoat")
if not (homework == "yes"):
    print(" Homework: Homework not completed. Finish it later!")
if weather == "rainy" and not (homework == "yes"):
    print("Homework:  Homework completed. Stay inside and finish it!")
elif weather == "sunny" and (homework == "yes")and not (day in ("Saturday", "Sunday")):
    print("Homework:  Homework completed. Go outside and enjoy the sun!")
elif day in ("Saturday", "Sunday") and weather == "sunny":
    print("Homework:  Homework completed. Enjoy your weekend!")
else:
    print("Homework:  Homework completed. Enjoy your day!")
print()
print("=== End of your plan ===")