anime = []

isCaloy = True

while isCaloy:
    ans = input("mahilig kaba manood ng anime..(y/n): ") == "y"
    if ans == True:
        title = input("Ano Pamagat ng Animee mo: ")
        anime.append(title)
        print(anime)
      
    else:
        isCaloy = False
        print(anime)