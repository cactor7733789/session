from abc import ABC, abstractmethod
class BaseCharacter(ABC):
    def __init__(self, hp):
        self.__base_hp = hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        raise NotImplementedError

    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        raise TypeError("Chỉ có thể cộng với nhân vật khác.")

class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Warrior(BaseCharacter):
    def __init__(self, hp, strength):
        super().__init__(hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5

class Spellblade(Warrior, MagicalStance):
    def __init__(self, hp, strength):
        super().__init__(hp, strength)

    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magic_damage = MagicalStance.attack_enemy(self)
        return physical_damage + magic_damage

class VolcanoZone:
    def activate_buff(self, character):
        print(
            f"Volcano Zone kích hoạt buff cho "
            f"{character.__class__.__name__}"
        )

def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

def show_mro():
    for cls in Spellblade.__mro__:
        print(cls.__name__)

current_hero = None

def main(): 
    while True:
        print("""
    ========== RPG MENU ==========
    1. Khởi tạo Spellblade
    2. Giao tranh
    0. Thoát
    ==============================
    """)

        choice = input("Chọn chức năng: ")

        match choice:
            case "1":
                hp = int(input("Nhập HP: "))
                strength = float(input("Nhập Strength: "))
                current_hero = Spellblade(hp, strength)
                print(f"\nTổng HP cộng hưởng: {current_hero + current_hero}")
                print("\nMRO:")
                show_mro()

            case "2":
                if current_hero is None:
                    print("Chưa khởi tạo nhân vật.")
                    continue
                damage = current_hero.attack_enemy()
                print(f"Sát thương tổng hợp: {damage}")
                volcano = VolcanoZone()
                apply_battleground_effect(volcano, current_hero)

            case "0":
                print("Kết thúc chương trình.")
                break

            case _:
                print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
