import robot

def jugar():
    print("=== Pedra, Paper, Tisora ===")
    
    print("Tria la teva opcio:")
    print("1 joc al que arribe a 3")
    print("2. al millo de 5 crack")

    modo = input("Introdueix el numero del mode de joc: ")
    match modo:
        case "1":
            max_punts = 3
            max_rondes = None
        case "2":
            max_punts = None
            max_rondes = 5
        
        case _:
            print("Escull el mode que valid crack")
            max_punts = 3
  
    punts_jugador = 0 
    punts_robot = 0
    rondes_jugades = 0
    
    while True:
        if max_rondes is not None and rondes_jugades >= max_rondes:
            print("S'han acabat les rondes!")
            break
        if max_punts is not None and (punts_jugador >= max_punts or punts_robot >= max_punts):
            print("S'ha arribat al maxim de punts!")
            break
        rondes_jugades += 1
        print(f"\nRonda {rondes_jugades}")
        print("Tria: pedra, paper o tisora")
        eleccio_jugador = input("La teva eleccio: ").lower()
        
        if eleccio_jugador not in robot.robot.game:
            print("Eleccio no valida. Torna-ho a intentar.")
            continue   
        eleccio_robot = robot.robot().playing()
        print(f"El robot ha triat: {eleccio_robot}")
        
        if eleccio_jugador == eleccio_robot:
            print("Empat!")
        elif (eleccio_jugador == "pedra" and eleccio_robot == "tisora") or \
             (eleccio_jugador == "paper" and eleccio_robot == "pedra") or \
             (eleccio_jugador == "tisora" and eleccio_robot == "paper"):    
            print("Has guanyat aquesta ronda!")
            punts_jugador += 1            

        else:
            print("El robot ha guanyat aquesta ronda!")
            punts_robot += 1
            
        print(f"\nPunts finals - Tu: {punts_jugador}, Robot: {punts_robot}")
        
    if punts_jugador > punts_robot:
        print("Has guanyat el joc!")
    elif punts_jugador < punts_robot:
        print("El robot ha guanyat el joc!")
    else:
        print("El joc ha acabat en empat!")
    

def nana():
    
    import random
    
    print("Benvinguts al joc de averigua el numero!")
    numero_secret = random.randint(1, 100)
    intents = 0
    
    while True:
        intent = int(input("Introdueix un numero entre 1 i 100: "))
        
        
        if numero_secret > 0 or numero_secret < 101:
            intents += 1
            if intent < numero_secret:
                print("Massa baix! Prova de nou.")
            elif intent > numero_secret:
                print("Massa alt! Prova de nou.")
            elif intent == numero_secret:
                print(f"Felicitats! Has encertat el numero {numero_secret} en {intents} intents.")
                break
        else:
            print("Si us plau, introdueix un numero valid entre 1 i 100.")
            
if __name__ == "__main__":
    jugar()
    nana()