startGold = 1000
from enum import Enum


##cada clase de tropa tiene su fuerza inicial y años iniciales seateados en la clase
class Piquetero:
    def __init__(self, strength=5, years=18):
        self.strength = strength
        self.years = years
    def entrenar(self):
        self.strength += 3
    def __repr__(self):
        return f"Piquetero(strength={self.strength}, years={self.years})"


class Arquero:
    def __init__(self, strength=10, years=22):
        self.strength = strength
        self.years = years
    def entrenar(self):
        self.strength += 7
    def __repr__(self):
        return f"Arquero(strength={self.strength}, years={self.years})"


class Caballero:
    def __init__(self, strength=20, years=30):
        self.strength = strength
        self.years = years
    def entrenar(self):
        self.strength += 10
    def __repr__(self):
        return f"Caballero(strength={self.strength}, years={self.years})"
    

class Ejercito:
    def __init__(self, civilizacion):
        tropas = civilizacion.crear_tropas() ##llamo a la clase civilizacion para crear las tropas seteadas x cada civ
        self.piqueteros = tropas["piqueteros"] ##llama por el diccionario clave valor
        self.arqueros = tropas["arqueros"]
        self.caballeros = tropas["caballeros"]
        self.gold = startGold ##oro inicial
        self.historial = [] #historial inicial


    def remover_tropas_fuertes(self, cantidad): ##mas simple agrego la funcion al ejercito y remuevo sin tener que mandarlo como tal como funcion separada
        todas = self.piqueteros + self.arqueros + self.caballeros
        todas.sort(key=lambda t: t.strength, reverse=True)
        eliminadas = todas[:cantidad]
        for tropa in eliminadas:
            if tropa in self.piqueteros:
                self.piqueteros.remove(tropa)
            elif tropa in self.arqueros:
                self.arqueros.remove(tropa)
            elif tropa in self.caballeros:
                self.caballeros.remove(tropa)


##seteo las civ para en el futuro solo tener que agregar la nueva civ y agregarla al enum
class Chinos:
    def crear_tropas(self):
        return {
            "piqueteros": [Piquetero() for _ in range(2)],
            "arqueros": [Arquero() for _ in range(25)],
            "caballeros": [Caballero() for _ in range(2)]
        }

class Ingleses:
    def crear_tropas(self):
        return {
            "piqueteros": [Piquetero() for _ in range(10)],
            "arqueros": [Arquero() for _ in range(10)],
            "caballeros": [Caballero() for _ in range(10)]
        }

class Bizantinos:
    def crear_tropas(self):
        return {
            "piqueteros": [Piquetero() for _ in range(5)],
            "arqueros": [Arquero() for _ in range(8)],
            "caballeros": [Caballero() for _ in range(15)]
        }


class Civilizations(Enum):
    CHINOS = 1
    INGLESES = 2
    BIZANTINOS = 3

##creo al jugador el objeto que contiene todo
class Player:
    def __init__(self, civilizacion, num_ejercitos):
        self.civilizacion = civilizacion
        self.ejercitos = [Ejercito(civilizacion) for _ in range(num_ejercitos)]

def main():
    print("Ingrese 1 para Chinos")
    print("Ingrese 2 para Ingleses")
    print("Ingrese 3 para Bizantinos")
    print("Ingrese numero de la civilización que desea: ")
    players = []
    numberCiv = int(input("Cuantas Jugadores va a haber?: "))

    for i in range(numberCiv):
        numero = int(input("Ingrese el numero de la civilización que desea: "))
        num_ejercitos = int(input("Cuantos ejercitos desea crear para esta civilizacion?: "))

        if numero == Civilizations.CHINOS.value:
            players.append(Player(Chinos(), num_ejercitos))
        elif numero == Civilizations.INGLESES.value:
            players.append(Player(Ingleses(), num_ejercitos))
        elif numero == Civilizations.BIZANTINOS.value:
            players.append(Player(Bizantinos(), num_ejercitos))
        else:
            print("Número inválido. Saliendo del programa.")
            return

    while True:
        number = int(input("Ingrese el jugador que va a operar :"))
        player = players[number - 1]

        operation = int(input("Ingrese 1 para ver unidades, 2 para ver oro , 3 para atacar, 4 ver todos los imperios (ejercitos y jugadores), 5 para transformar tropas, 6 entrenar tropas, 7 ver años de una tropa , 8 ver registro de batallas , 9 para ver estadisticas de cada tropa, 0 para salir:  "))
        if operation == 1:
            for idx, ejercito in enumerate(player.ejercitos):
                print(f"Ejercito {idx + 1}:")
                print("Piqueteros:", len(ejercito.piqueteros))
                print("Arqueros:", len(ejercito.arqueros))
                print("Caballeros:", len(ejercito.caballeros))
        elif operation == 2:
            for idx, ejercito in enumerate(player.ejercitos):
                print(f"Ejercito {idx + 1} Oro disponible: {ejercito.gold}")
        elif operation == 3:
            target = int(input("Ingrese el jugador al que desea atacar: "))
            if target < 1 or target > len(players) or target == number:
                print("Jugador inválido.")
                continue ##salta a la proxima iteracion del while

            ejercito_atacante = int(input(f"Ingrese el número de ejercito atacante (1 a {len(player.ejercitos)}): "))
            ejercito_defensor = int(input(f"Ingrese el número de ejercito defensor (1 a {len(players[target-1].ejercitos)}): "))

            attacker = player.ejercitos[ejercito_atacante - 1]
            defender = players[target - 1].ejercitos[ejercito_defensor - 1]

            piqueteros_strength = sum(p.strength for p in attacker.piqueteros)
            arqueros_strength = sum(a.strength for a in attacker.arqueros)
            caballeros_strength = sum(c.strength for c in attacker.caballeros)
            attack_strength = piqueteros_strength + arqueros_strength + caballeros_strength

            piqueteros_def = sum(p.strength for p in defender.piqueteros)
            arqueros_def = sum(a.strength for a in defender.arqueros)
            caballeros_def = sum(c.strength for c in defender.caballeros)
            defense_strength = piqueteros_def + arqueros_def + caballeros_def

            print(f"Fuerza de ataque: {attack_strength}")
            print(f"Fuerza de defensa: {defense_strength}")

            if attack_strength > defense_strength:
                attacker.gold += 100
                defender.gold -= 100
                defender.remover_tropas_fuertes(2)
                battleLogs = f"Jugador {number} atacó al Jugador {target} y ganó. fuerza de ataque: {attack_strength}, fuerza de defensa: {defense_strength}."    
                defender.historial.append(battleLogs)
                attacker.historial.append(battleLogs)
                print(f"Jugador {number} ha ganado y robó 100 de oro al Jugador {target}.")
            elif attack_strength < defense_strength:
                print(f"Jugador {number} ha perdido el ataque contra el Jugador {target}.")

                attacker.gold -= 100
                defender.gold += 100
                
                attacker.remover_tropas_fuertes(2)
                battleLogs = f"Jugador {target} defendio al Jugador {number} y ganó. fuerza de ataque: {attack_strength}, fuerza de defensa: {defense_strength}."    
                attacker.historial.append(battleLogs)
                defender.historial.append(battleLogs)    
            elif attack_strength == defense_strength:

                attacker.gold -= 100
                defender.gold -= 100
                defender.remover_tropas_fuertes(1)
                attacker.remover_tropas_fuertes(1) #le quito un tropa a cada uno la mas fuertre de ese ejercito
                battleLogs = f"Jugador {number} atacó al Jugador {target} y empataron. fuerza de ataque: {attack_strength}, fuerza de defensa: {defense_strength}."
                attacker.historial.append(battleLogs)
                defender.historial.append(battleLogs)      

        elif operation == 4:
            for id, ejr in enumerate(players):
                print(f"Jugador {id + 1}:")
                for j, ejercito in enumerate(ejr.ejercitos):
                    print(f"  Ejercito {j + 1}:")
                    print("    Piqueteros:", len(ejercito.piqueteros))
                    print("    Arqueros:", len(ejercito.arqueros))
                    print("    Caballeros:", len(ejercito.caballeros))
                    print("    Oro disponible:", ejercito.gold)
        elif operation == 5:
            ejercito_id = int(input(f"Ingrese el número de ejercito (1 a {len(player.ejercitos)}): "))
            ejercito = player.ejercitos[ejercito_id - 1]
            troop_type = int(input("Ingrese 1 para transformar Piqueteros a Arqueros, 2 para transformar Arqueros a Caballeros: "))
            if troop_type == 1 and len(ejercito.piqueteros) > 0 and ejercito.gold >= 30:
                ejercito.piqueteros.pop()
                ejercito.arqueros.append(Arquero())
                ejercito.gold -= 30
                
                print("Piquetero transformado en Arquero.")
            elif troop_type == 2 and len(ejercito.arqueros) > 0 and ejercito.gold >= 40:
                ejercito.arqueros.pop()
                ejercito.caballeros.append(Caballero())
                ejercito.gold -= 40

                print("Arquero transformado en Caballero.")
            else:
                print("No hay suficientes tropas para transformar o no dispone del oro suficiente.")
        elif operation == 6:
            ejercito_idx = int(input(f"Ingrese el número de ejercito (1 a {len(player.ejercitos)}): "))
            ejercito = player.ejercitos[ejercito_idx - 1]
            troop_type = int(input("Ingrese 1 para entrenar Piqueteros, 2 para Arqueros, 3 para Caballeros: "))
            if troop_type == 1 and ejercito.gold >= 10:
                picSelected = int(input(f"Ingrese el numero del Piquetero a entrenar (1 a {len(ejercito.piqueteros)}): ")) - 1
                ejercito.piqueteros[picSelected].strength += 3
                ejercito.gold -= 10
                print("Piquetero entrenado.")
            elif troop_type == 2 and ejercito.gold >= 20:
                arqSelected = int(input(f"Ingrese el numero del Arquero a entrenar (1 a {len(ejercito.arqueros)}): ")) - 1
                ejercito.arqueros[arqSelected].strength += 7
                ejercito.gold -= 20
                print("Arquero entrenado.")
            elif troop_type == 3 and ejercito.gold >= 30:
                cabSelected = int(input(f"Ingrese el numero del Caballero a entrenar (1 a {len(ejercito.caballeros)}): ")) - 1
                ejercito.caballeros[cabSelected].strength += 10
                ejercito.gold -= 30
                print("Caballero entrenado.")
        elif operation == 7:
            ejercito_id = int(input(f"Ingrese el número de ejercito (1 a {len(player.ejercitos)}): "))
            ejercito = player.ejercitos[ejercito_id - 1]
            troop_type = int(input("Ingrese 1 para Piqueteros, 2 para Arqueros, 3 para Caballeros: "))
            if troop_type == 1:
                for idx, tropa in enumerate(ejercito.piqueteros):
                    print(f"Piquetero {idx + 1}: {tropa.years} años")
            elif troop_type == 2:
                for idx, tropa in enumerate(ejercito.arqueros):
                    print(f"Arquero {idx + 1}: {tropa.years} años")
            elif troop_type == 3:
                for idx, tropa in enumerate(ejercito.caballeros):
                    print(f"Caballero {idx + 1}: {tropa.years} años")
        elif operation == 8:
            ejercito_id = int(input(f"Ingrese el número de ejercito (1 a {len(player.ejercitos)}): "))
            ejercito = player.ejercitos[ejercito_id - 1]
            print("Registro de batallas:")
            for log in ejercito.historial:
                print(log)
        elif operation == 9:
            for idx, ejercito in enumerate(player.ejercitos):
                print(f"Ejercito {idx + 1}:")
                for t in ejercito.piqueteros:
                    print(f"  Piquetero - Fuerza: {t.strength}, Años: {t.years}")
                for t in ejercito.arqueros:
                    print(f"  Arquero - Fuerza: {t.strength}, Años: {t.years}")
                for t in ejercito.caballeros:
                    print(f"  Caballero - Fuerza: {t.strength}, Años: {t.years}")
        elif operation == 0:
            print("Juego finalizado.")
            break        

if __name__ == "__main__":
    main()
