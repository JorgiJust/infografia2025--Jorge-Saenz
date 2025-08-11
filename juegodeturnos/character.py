import random

class Character:
    def __init__(self, name: str, hp: float, base_damage: float,
                 parry_prob: float = 0.0, crit_prob: float = 0.0,
                 defense: float = 0.0):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.base_damage = base_damage
        self.parry_prob = parry_prob
        self.crit_prob = crit_prob
        self.defense = defense
        self._is_alive = True  # atributo privado

    @property
    def is_alive(self):
        return self._is_alive

    @is_alive.setter
    def is_alive(self, value: bool):
        self._is_alive = value

    def attack(self, target):
        if not self.is_alive:
            print(f"{self.name} está muerto y no puede atacar.")
            return

        if not target.is_alive:
            print(f"{target.name} ya está muerto, no se puede atacar.")
            return

        # Chequeo de esquivar (si el target tiene evade_chance)
        evade = getattr(target, "evade_chance", 0.0)
        if evade > 0 and random.random() < evade:
            print(f"{target.name} evadió el ataque de {self.name}!")
            return

        # Chequeo de parry
        if not getattr(target, "ignore_parry", False) and random.random() < target.parry_prob:
            print(f"{target.name} parryó el ataque de {self.name}!")
            return

        # Calcular si es crítico
        is_crit = random.random() < self.crit_prob

        # Daño base
        damage = self.base_damage

        # Multiplicador crítico
        crit_multiplier = getattr(self, "crit_multiplier", 2.0)
        if is_crit:
            damage *= crit_multiplier

        # Si el ataque ignora defensa (p.ej. Assassin crítico punto débil)
        ignore_defense = getattr(self, "ignore_defense_on_attack", False)

        # Aplicar defensa del objetivo si no se ignora
        if not ignore_defense:
            damage = damage * (1 - target.defense)

        # Evitar daño negativo
        damage = max(0, damage)

        # Infligir daño
        actual_damage = target.hurt(damage, attacker=self, is_crit=is_crit)

        # Mensaje de daño
        crit_text = " CRÍTICO" if is_crit else ""
        print(f"{self.name} atacó a {target.name}{crit_text} y causó {actual_damage:.1f} de daño.")

    def hurt(self, damage: float, *, ignore_parry=False, ignore_defense=False,
             ignore_evasion=False, attacker=None, is_crit=False) -> float:
        if not self.is_alive:
            return 0.0

        # Aplicar defensa si no se ignora
        if not ignore_defense:
            damage = damage * (1 - self.defense)

        # Evitar daño negativo
        damage = max(0, damage)

        # Reducir HP
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            self.is_alive = False
            print(f"{self.name} ha muerto.")

        return damage

    def __str__(self):
        estado = "VIVO" if self.is_alive else "MUERTO"
        return (f"{self.name}: HP={self.hp:.1f}/{self.max_hp}, "
                f"Daño Base={self.base_damage}, Defensa={self.defense}, Estado={estado}")
