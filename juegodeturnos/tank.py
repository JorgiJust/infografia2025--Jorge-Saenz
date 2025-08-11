from character import Character

class Tank(Character):
    def __init__(self, name: str):
        super().__init__(name=name, hp=500, base_damage=10, parry_prob=0.30, crit_prob=0.10, defense=0.40)
        self.chosen_ability = None
        self.preparing = False
        self.attackers_this_round = {}
        self.prepare_used = False
        self.ignorante_active = False

 

    def choose_ability(self, choice: int):
        if choice == 1:
            self.chosen_ability = "preparar_defensa"
        else:
            self.chosen_ability = "ignorante"
            self.ignorante_active = True

    def activate_prepare(self):
        if self.prepare_used:
            print(f"{self.name} ya usó Preparar defensa anteriormente.")
            return False
        self.preparing = True
        self.attackers_this_round.clear()
        self.prepare_used = True
        print(f"{self.name} se prepara (Preparar defensa). Recibirá 50% del daño y registrará atacantes para contraatacar.")
        return True

    def record_incoming(self, attacker, raw_damage: float):
        if attacker is None:
            return
        cur = self.attackers_this_round.get(attacker, 0.0)
        self.attackers_this_round[attacker] = cur + (raw_damage or 0.0)

    def hurt(self, damage: float, *, ignore_parry=False, ignore_defense=False,
             ignore_evasion=False, attacker=None, is_crit=False) -> float:
        raw_damage = damage
        if self.ignorante_active and is_crit:
            raw_damage = raw_damage * 0.25

        if self.preparing:
            self.record_incoming(attacker, raw_damage)
            damage_to_apply = raw_damage * 0.5
            return super().hurt(damage_to_apply,
                                ignore_parry=ignore_parry,
                                ignore_defense=ignore_defense,
                                ignore_evasion=ignore_evasion,
                                attacker=attacker,
                                is_crit=is_crit)
        else:
            return super().hurt(raw_damage,
                                ignore_parry=ignore_parry,
                                ignore_defense=ignore_defense,
                                ignore_evasion=ignore_evasion,
                                attacker=attacker,
                                is_crit=is_crit)

    def perform_counterattack(self):
        if not self.preparing:
            return
        if self.attackers_this_round:
            print(f"{self.name} lanza sus contraataques!")
            for attacker, recorded_raw in list(self.attackers_this_round.items()):
                if not getattr(attacker, "is_alive", True):
                    continue
                dmg = recorded_raw * 2.0
                print(f"{self.name} contraataca a {attacker.name} por {dmg:.1f} (2x daño registrado).")
                attacker.hurt(dmg)
        else:
            print(f"{self.name} se preparó pero nadie lo atacó.")
            if self.hp == self.max_hp:
                self.prepare_used = False
                print(f"{self.name} está a full vida. Se reembolsa Preparar defensa.")
            else:
                heal = round(self.max_hp * 0.20)
                self.hp = min(self.max_hp, self.hp + heal)
                print(f"{self.name} recupera {heal} HP. HP ahora {self.hp}/{self.max_hp}.")

        self.preparing = False
        self.attackers_this_round.clear()
