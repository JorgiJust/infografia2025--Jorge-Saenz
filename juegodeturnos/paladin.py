from character import Character
import random

class Paladin(Character):
    def __init__(self, name: str):
        super().__init__(name=name, hp=350, base_damage=9, parry_prob=0.25, crit_prob=0.05, defense=0.30)
        self.chosen_ability = None  # "ayuda_celestial" o "sacrificio"
        self.ayuda_turns = 2
        self.ayuda_active = False
        self.ayuda_applied_once = False
        self.sacrificio_used = False

    def choose_ability(self, choice: int):
        if choice == 1:
            self.chosen_ability = "ayuda_celestial"
            self.ayuda_active = True
        else:
            self.chosen_ability = "sacrificio"

    def activar_ayuda_celestial(self):
        self.choose_ability(1)
        print(f"{self.name} activó Ayuda Celestial.")

    def activar_sacrificio(self):
        self.choose_ability(2)
        print(f"{self.name} activó Sacrificio Sagrado.")

    def ayuda_celestial_aplicar(self, muertes_en_turno=0):
        if self.chosen_ability != "ayuda_celestial":
            return
        if self.ayuda_turns > 0:
            if not self.ayuda_applied_once:
                self.base_damage *= 2.0
                self.defense *= 2.0
                self.parry_prob = min(1.0, self.parry_prob * 2.0)
                self.crit_prob = min(1.0, self.crit_prob * 2.0)
                self.ayuda_applied_once = True
                print(f"{self.name} recibe Ayuda Celestial: stats x2 por 2 turnos.")
            self.ayuda_turns -= 1
            if self.ayuda_turns == 0:
                self.base_damage /= 2.0
                self.defense /= 2.0
                self.defense *= 0.8
                print(f"{self.name} pierde efecto celestial: defensa -20% permanente.")

    def sacrificio_sagrado(self, target):
        if self.sacrificio_used:
            print(f"{self.name} ya usó Sacrificio Sagrado.")
            return False
        self.sacrificio_used = True
        self.defense *= 0.5
        is_crit = random.random() <= self.crit_prob
        mult = 2.0 if is_crit else 1.0
        damage = self.base_damage * 3.0 * mult
        print(f"{self.name} usa Sacrificio Sagrado sobre {target.name} por {damage:.1f} daño {'(CRÍTICO)' if is_crit else ''}. Ignora parry y evasión.")
        target.hurt(damage, ignore_parry=True, ignore_defense=False, ignore_evasion=True, attacker=self, is_crit=is_crit)
        return True
