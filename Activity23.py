Inyusha = ["halfdemon","weilding Tessiaga","hotblooded"]
Sesshomaru =["powefulldemon","weilding Tenseiga  "," the Bakusaiga"]
Kagome_Higurash = ["teenage girl","Bone Eater","reincarnation of Kikyo"]

Recca = [" Flame Dragons","Hokage Clan"," main protagonist"]
Tokiya = [" water-element sword Ensui","sharp swordsman","A calm guy"]
Yanagi = ["natural healing power","A gentle high school","eincarnation of Princess Sakura"]

Conan = ["sharp high school detective ","nder the alias Conan Edogawa ","taking the APTX 4869 drug"]
Kogoro =[" private detective","Sleeping Kogoro","voice changer to solve cases"]

Gon = ["A spirited young","his father, Ging","boy from Whale"]
Killua =[" former assassin","Zoldyck family","uses Transmutation Nen"]

Eugene = ["Spirit Detective","Spirit Gun","fights paranormal threats"]
Kazuma = ["loud-mouthed rival ","manifest a supernatural ","the Spirit Sword"]

inyusha_ = {"Inyusha": Inyusha, "Sesshomaru": Sesshomaru, "Kagome_Higurash":Kagome_Higurash, }
flame_recca = {"Recca": Recca , "Tokiya": Tokiya, "Yanagi": Yanagi,}
detective_x ={"Conan": Conan, "Kogoro": Kogoro,}
hunter_x = {"Gon": Gon, "Killua ": Killua, }
ghost_f = {"Eugene": Eugene, "Kazuma": Kazuma,}

shonen = {"Inuyasha": inyusha_, "FlameRecca": flame_recca, "DectectiveConan": detective_x }
isekai = {"HunterXHunter": hunter_x , "GhostFigther": ghost_f}


anime = {"Old Anime": shonen, "New Anime": isekai}

print("----1. Up down level  at time ----")
print(anime["Old Anime"]["Inuyasha"]["Inyusha"][1])

print("---2. Loop level 1: categories---")
for category in anime:
    print(category)

print() 