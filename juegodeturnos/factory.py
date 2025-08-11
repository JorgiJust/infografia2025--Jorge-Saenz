# factory.py
from rogue import Rogue
from tank import Tank
from wizard import Wizard
from paladin import Paladin
from assassin import Assassin

ROLES = {
    "rogue": Rogue,
    "tank": Tank,
    "wizard": Wizard,
    "paladin": Paladin,
    "assassin": Assassin
}

def create(role: str, name: str):
    role = role.lower()
    if role not in ROLES:
        raise ValueError(f"Rol desconocido: {role}")
    return ROLES[role](name)
