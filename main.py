
def autumn():
    print("Weather in autumn: ")
    print("temps are more cool")
    print("leaves falling off trees")
    print("Lot of days with wind")
    print("Little rain")

def spring():
    print("Weather in spring:")
    print("temps are more warn")
    print("Flowers bloom")
    print("Decent amount of rain")
    print("More hot days")

    def weather():
        season = input("Enter a season (autumn/spring): ")
        if season == "autumn":
            autumn()
        elif season == "spring":
            spring()
        else:
            print("Invalid season. Please enter 'autumn' or 'spring'.")
