aanmeldingen = set()
playlist = []
status = {}
 
 
def menu():
    print("Schoolfeest")
    print("1. Aanmelden")
    print("2. Bekijk aanmeldingen")
    print("3. Muziek toevoegen")
    print("4. Bekijk playlist")
    print("5. Aanwezigheid")
    print("6. Stoppen")
 
 
def aanmelden():
    naam = input("Naam: ")
 
    if naam not in aanmeldingen:
        aanmeldingen.add(naam)
        status[naam] = (False, False)
        print("Persoon aangemeld")
    else:
        print("Deze persoon is al aangemeld")
 
 
def bekijk_aanmeldingen():
    for naam in aanmeldingen:
        print(naam)
 
 
def muziek_toevoegen():
    titel = input("Titel: ")
    artiest = input("Artiest: ")
 
    playlist.append((artiest, titel))
 
 
def bekijk_playlist():
    for nummer in playlist:
        print(nummer)
 
 
def aanwezigheid():
    naam = input("wie is aanwezig? ")
 
    if naam in status:
        aanwezig = [naam]
        print("aanwezigheid verwerkt")
    else:
        print("niet aangemeld")
 
 
 
while True:
    menu()
 
    keuze = input("maak keuze: ")
 
    match keuze:
        case "1":
            aanmelden()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            muziek_toevoegen()
        case "4":
            bekijk_playlist()
        case "5":
            aanwezigheid()
        case "6":
            print("doei")
            break
        case _:
            print("ongeldige keuze")