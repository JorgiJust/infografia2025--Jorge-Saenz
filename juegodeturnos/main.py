import random
from rogue import Rogue
from tank import Tank
from wizard import Wizard
from paladin import Paladin
from assassin import Assassin

CLASES = {
    "1": Rogue,
    "2": Tank,
    "3": Wizard,
    "4": Paladin,
    "5": Assassin
}

def elegir_clase(num_jugador):
    print(f"\nJugador {num_jugador}, elige tu clase:")
    print("1) Rogue")
    print("2) Tank")
    print("3) Wizard")
    print("4) Paladin")
    print("5) Assassin")
    eleccion = input("Número de clase (1-5): ")
    while eleccion not in CLASES:
        eleccion = input("Número válido de clase (1-5): ")
    return CLASES[eleccion]

def elegir_habilidad(personaje):
    print(f"\nElige habilidad para {personaje.name}:")
    if isinstance(personaje, Rogue):
        print("1) Criticamente")
        print("2) Potencia")
    elif isinstance(personaje, Tank):
        print("1) Preparar defensa")
        print("2) Ignorante")
    elif isinstance(personaje, Wizard):
        print("1) Fuego Álmico")
        print("2) Aprendiz de magia")
    elif isinstance(personaje, Paladin):
        print("1) Ayuda celestial")
        print("2) Sacrificio sagrado")
    elif isinstance(personaje, Assassin):
        print("1) Punto débil")
        print("2) Evasión del asesino")

    eleccion = input("Ingresa 1 o 2: ")
    while eleccion not in ["1", "2"]:
        eleccion = input("Ingresa 1 o 2: ")
    return int(eleccion)

def aplicar_habilidad(personaje, eleccion):
    personaje.chosen_ability = eleccion
    if isinstance(personaje, Rogue):
        if eleccion == 1:
            personaje.choose_ability(1)
            print(f"{personaje.name} eligió Criticamente.")
        else:
            personaje.choose_ability(2)
            print(f"{personaje.name} eligió Potencia.")
    elif isinstance(personaje, Tank):
        personaje.choose_ability(eleccion)
        if eleccion == 1:
            print(f"{personaje.name} eligió Preparar defensa (se podrá activar en su turno).")
        else:
            print(f"{personaje.name} eligió Ignorante (reduce daño crítico recibido).")
    elif isinstance(personaje, Wizard):
        personaje.choose_ability(eleccion)
        if eleccion == 1:
            print(f"{personaje.name} podrá usar Fuego Álmico UNA vez durante la batalla.")
        else:
            print(f"{personaje.name} eligió Aprendiz de magia.")
    elif isinstance(personaje, Paladin):
        personaje.choose_ability(eleccion)
        if eleccion == 1:
            print(f"{personaje.name} eligió Ayuda celestial.")
        else:
            print(f"{personaje.name} podrá usar Sacrificio sagrado.")
    elif isinstance(personaje, Assassin):
        personaje.choose_ability(eleccion)
        if eleccion == 1:
            print(f"{personaje.name} eligió Punto débil.")
        else:
            print(f"{personaje.name} eligió Evasión del asesino.")

def elegir_objetivo(jugador_actual, jugadores):
    enemigos_vivos = [p for p in jugadores if p != jugador_actual and p.is_alive]
    if not enemigos_vivos:
        return None
    print(f"\nTurno de {jugador_actual.name}. Elige objetivo para atacar:")
    for i, enemigo in enumerate(enemigos_vivos):
        print(f"{i+1}) {enemigo.name} - HP: {enemigo.hp}/{enemigo.max_hp}")
    idx = input("Número objetivo: ")
    while not (idx.isdigit() and 1 <= int(idx) <= len(enemigos_vivos)):
        idx = input("Número válido de objetivo: ")
    return enemigos_vivos[int(idx) - 1]

def usar_habilidad_activable(jugador, objetivo):
    # Tank: Preparar defensa (si eligió 1)
    if isinstance(jugador, Tank) and jugador.chosen_ability == 1 and not jugador.preparing:
        usar = input(f"{jugador.name}, ¿usar Preparar Defensa ahora? (s/n): ").lower()
        if usar == "s":
            jugador.activate_prepare()
            return True

    # Wizard: Fuego Álmico (si eligió 1)
    if isinstance(jugador, Wizard) and jugador.chosen_ability == 1 and not jugador.fuego_used:
        usar = input(f"{jugador.name}, ¿usar Fuego Álmico en {objetivo.name}? (s/n): ").lower()
        if usar == "s":
            jugador.use_fuego_almico(objetivo)
            return True

    # Paladin: Sacrificio sagrado (si eligió 2)
    if isinstance(jugador, Paladin) and jugador.chosen_ability == 2 and not jugador.sacrificio_used:
        usar = input(f"{jugador.name}, ¿usar Sacrificio Sagrado en {objetivo.name}? (s/n): ").lower()
        if usar == "s":
            jugador.use_sacrificio(objetivo)
            return True

    return False

def aplicar_efectos_final_turno(jugadores):
    for pj in jugadores:
        if not pj.is_alive:
            continue
        # Rogue potencia
        if isinstance(pj, Rogue) and pj.chosen_ability == 2:
            pj.end_of_round_effect()
        # Wizard aprendiz y quemadura
        if isinstance(pj, Wizard):
            if pj.chosen_ability == 2:
                pj.end_of_round_aprendiz(enemy_died_this_round=False)  # Simplificado sin muerte detectada
            if pj.chosen_ability == 1:
                pj.apply_burn_tick()
        # Paladin ayuda celestial
        if isinstance(pj, Paladin) and pj.chosen_ability == 1:
            pj.apply_ayuda_start_of_turn()
        # Assassin fin de ronda
        if isinstance(pj, Assassin):
            pj.end_of_round_effect()

    # Tanks: contraataques
    for pj in jugadores:
        if not pj.is_alive:
            continue
        if isinstance(pj, Tank):
            pj.perform_counterattack()

def main():
    print("Inicio del juego de personajes.")
    n = input("Número de jugadores (2-4): ")
    while n not in ["2", "3", "4"]:
        n = input("Ingresa un número válido (2-4): ")
    n = int(n)

    jugadores = []
    for i in range(1, n + 1):
        Clase = elegir_clase(i)
        pj = Clase(f"Jugador {i} - {Clase.__name__}")
        jugadores.append(pj)

    # Elegir habilidades
    for pj in jugadores:
        elec = elegir_habilidad(pj)
        aplicar_habilidad(pj, elec)

    random.shuffle(jugadores)

    turno = 1
    while sum(1 for p in jugadores if p.is_alive) > 1:
        print(f"\n--- Turno {turno} ---")
        for p in jugadores:
            print(p)

        for pj in list(jugadores):
            if not pj.is_alive:
                continue
            objetivo = elegir_objetivo(pj, jugadores)
            if objetivo is None:
                break

            habilidad_usada = usar_habilidad_activable(pj, objetivo)
            if habilidad_usada:
                continue

            pj.attack(objetivo)

        aplicar_efectos_final_turno([p for p in jugadores if p.is_alive])

        turno += 1

    vivos = [p for p in jugadores if p.is_alive]
    if len(vivos) == 1:
        print(f"\n¡El ganador es {vivos[0].name}!")
    else:
        print("\nNo hay ganador.")

if __name__ == "__main__":
    main()
