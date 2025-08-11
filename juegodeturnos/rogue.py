from character import Character
import random

class Rogue(Character):
    def __init__(self, name: str):
        super().__init__(name=name, hp=100, base_damage=20, parry_prob=0.05, crit_prob=0.0, defense=0.05)
        self.chosen_ability = None  # "criticamente" o "potencia"
        self.crit_multiplier = 2.0

    def choose_ability(self, choice: int):
        if choice == 1:
            self.chosen_ability = "criticamente"
        else:
            self.chosen_ability = "potencia"

    def criticamente(self):
        self.choose_ability(1)
        print(f"{self.name} activó la habilidad Criticamente.")

    def activar_potencia(self):
        self.choose_ability(2)
        print(f"{self.name} activó la habilidad Potencia.")

    def use_ability_on_turn(self):
        if self.chosen_ability == "criticamente":
            if self.crit_prob == 0.0:
                self.crit_prob = 0.4
            self.crit_multiplier = 2.5
            print(f"{self.name} activó Criticamente: críticos desbloqueados y multiplicador x2.5.")

    def end_of_round_effect(self):
        if self.chosen_ability == "potencia":
            aumento = self.base_damage * 0.20
            self.base_damage += aumento
            print(f"{self.name} (Potencia) incrementa su daño a {self.base_damage:.2f}.")
