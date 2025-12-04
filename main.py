while(True):
    print("!Benvingut al joc de lluckito !")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a Nana")
    print("3. Sortir")
    opcio = input("Tria una opcio (1-3): ")
    
    match opcio:
        case "1":
            import jocs
            jocs.jugar()
        case "2":
            import jocs
            jocs.nana()
        case "3":
            print("Gracies per jugar! Fins aviat!")
            break