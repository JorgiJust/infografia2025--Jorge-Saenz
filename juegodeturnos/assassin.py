from character import Character
import random

class Assassin(Character):
    def __init__(self, name: str):
        super().__init__(name=name, hp=90, base_damage=25, parry_prob=0.10, crit_prob=0.45, defense=0.10)
        self.chosen_ability = None  # "punto_debil" o "evasion"
        self.punto_debil_active = False
        self.evade_chance = 0.0  # si elige evasión, se establece
        self.crit_multiplier = 2.0

    def choose_ability(self, choice: int):
        if choice == 1:
            self.chosen_ability = "punto_debil"
            self.punto_debil_active = True
            self.crit_multiplier = 2.2
        else:
            self.chosen_ability = "evasion"
            self.evade_chance = 0.25  # 25% de esquivar (ejemplo)

    def punto_debil(self):
        self.choose_ability(1)
        print(f"{self.name} activó la habilidad Punto Débil.")

    def evasion(self):
        self.choose_ability(2)
        print(f"{self.name} activó la habilidad Evasión.")

    def attack(self, target):
        is_crit = random.random() <= self.crit_prob
        if is_crit and self.punto_debil_active:
            damage = self.base_damage * self.crit_multiplier
            print(f"{self.name} ataca a {target.name} CRÍTICO (Punto Débil) por {damage:.1f} (ignora DEF).")
            target.hurt(damage, ignore_defense=True, is_crit=True, attacker=self)
        else:
            damage = self.base_damage * (2.2 if (is_crit and self.punto_debil_active) else (2.0 if is_crit else 1.0))
            print(f"{self.name} ataca a {target.name} {'(CRÍTICO)' if is_crit else ''} por {damage:.1f}.")
            target.hurt(damage, is_crit=is_crit, attacker=self)

    def hurt(self, damage: float, *, ignore_parry=False, ignore_defense=False,
             ignore_evasion=False, attacker=None, is_crit=False) -> float:
        # Solo evade si eligió evasión y no ignora evasion (como en ataque Sacrificio)
        if self.chosen_ability == "evasion" and not ignore_evasion:
            evade_roll = random.random()
            if evade_roll < self.evade_chance:
                print(f"{self.name} esquiva el ataque de {attacker.name if attacker else 'enemigo'}!")
                return 0.0  # no recibe daño

        # De lo contrario, daño normal
        return super().hurt(damage, ignore_parry=ignore_parry, ignore_defense=ignore_defense,
                            ignore_evasion=ignore_evasion, attacker=attacker, is_crit=is_crit)

    def end_of_round_effect(self):
        if self.chosen_ability == "punto_debil" and self.punto_debil_active:
            old = self.crit_prob
            self.crit_prob = min(1.0, self.crit_prob + 0.03)
            print(f"{self.name} (Punto Débil) aumenta prob. crítico {old:.2f} -> {self.crit_prob:.2f}")
