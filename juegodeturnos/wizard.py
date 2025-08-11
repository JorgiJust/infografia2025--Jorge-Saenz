from character import Character

class Wizard(Character):
    def __init__(self, name: str):
        super().__init__(name=name, hp=80, base_damage=7, parry_prob=0.05, crit_prob=0.45, defense=0.05)
        self.chosen_ability = None  # "fuego_almico" o "aprendiz"
        self.fuego_used = False
        self.fuego_target = None
        self.aprendiz_active = False

    def choose_ability(self, choice: int):
        if choice == 1:
            self.chosen_ability = "fuego_almico"
        else:
            self.chosen_ability = "aprendiz"

    def fuego_almico(self, target):
        if self.fuego_used:
            print(f"{self.name} ya utilizó Fuego Álmico.")
            return False
        self.fuego_used = True
        self.fuego_target = target
        setattr(target, "burned_by", self)
        setattr(target, "burn_reducer_active", True)
        print(f"{self.name} aplica Fuego Álmico a {target.name}: ahora está quemado.")
        return True

    def aplicar_quemadura(self):
        t = self.fuego_target
        if t and getattr(t, "is_alive", False):
            tick = t.max_hp / 8.0
            print(f"Fuego Álmico: {t.name} recibe {tick:.1f} de daño verdadero (quemadura).")
            t.hurt(tick, ignore_parry=True, ignore_defense=True)
            if not t.is_alive:
                self.fuego_target = None

    def aprendiz_de_magia(self, enemigo_eliminado: bool):
        if self.chosen_ability != "aprendiz":
            return
        mult = 2 if enemigo_eliminado else 1
        dmg_increase = 0.10 * mult
        def_increase = 0.10 * mult
        crit_increase = 0.05 * mult
        self.base_damage *= (1.0 + dmg_increase)
        self.defense *= (1.0 + def_increase)
        self.crit_prob += crit_increase
        print(f"{self.name} (Aprendiz) aumenta stats: dmg x{1.0+dmg_increase:.2f}, def x{1.0+def_increase:.2f}, crit +{crit_increase:.2f}")
