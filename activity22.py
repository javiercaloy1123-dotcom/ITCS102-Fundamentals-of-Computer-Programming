buggy = ["The Clown", "Emperor of the Sea", "Magician"]
bigmom = ["BigMomPirates", "Emperor of the Sea", "Soru Soru no Mi"]
kaido = ["TheDragon", "The Strongest Creature", "Beasts Pirates"]

aizen = ["Kyōka Suigetsu", "Mirror Flower, Water Moon", "Kidō"]
kenpachi = ["Nozarashi", "Weather-Beaten One", "Shikai"]
toshiro = ["Ice-element Zanpakutō", "Hyōrinmaru", "10th Division"]

asta = ["Anti-magic swords", "Physical training", "Physical training"]
yuno = ["Wind Magic", "Spirit Magic", "Star Magic"]
luck = ["Lightning Magic", "High-velocity strikes", "Lightning armor"]

onepiece = {"Buggy": buggy, "BigMom": bigmom, "Kaido": kaido}
bleach = {"Aizen": aizen, "Kenpachi": kenpachi, "Toshiro": toshiro}
blackclover = {"Asta": asta, "Yuno": yuno, "Luck": luck}

shonen = {"One Piece": onepiece, "Bleach": bleach}
high_shonen = {"BlackClover": blackclover}

anime = {"Old Anime": shonen, "New Anime": high_shonen}

print("--- 1. Going down one level at a time ---")
print(anime["Old Anime"]["One Piece"]["Buggy"][1])

print()
print("--- 2. Loop level 1: Categories ---")
for category in anime:
    print(category)

print()
print("--- 3. Loop levels 1-2: Categories and titles ---")
for category, titles in anime.items():
    print(category)
    for title in titles:
        print("  -", title)

print()
print("--- 4. Loop ALL levels ---")
for category, titles in anime.items():
    print(category)
    for title, characters in titles.items():
        print("  " + title)
        for name, info in characters.items():
            print("    " + name)
            print("      Description:", info[0])
            print("      Power:", info[1])

print()
print("--- 5. Count every character ---")
count = 0
for titles in anime.values():
    for characters in titles.values():
        for name in characters:
            count += 1
print("Total Characters:", count)

print()
print("--- 6. Search for a character ---")
search = "Rem"
found = False
for category, titles in anime.items():
    for title, characters in titles.items():
        if search in characters:
            print(search, "is from", title, "(" + category + ")")
            print("Power:", characters[search][1])
            found = True
if not found:
    print(search, "not found.")
