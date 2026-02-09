def triple_attack(damage_one, damage_two, damage_three):
    return damage_one + damage_two + damage_three


def get_title(first_name, last_name, job):
    title = first_name + " " + last_name + " the " + job
    return title


def main():
    print("Fantasy Quest загружается...")
    print("Игра запущена!")


def to_celsius(f):
    return 5 / 9 * (f - 32)


def hours_to_seconds(hours):
    return hours * 60 * 60


def become_warrior(full_name, power):
    title = f"{full_name} the warrior"
    new_power = power
    return title, new_power


def curse(weapon_damage):
    lesser_cursed = weapon_damage * 0.5
    greater_cursed = weapon_damage * 0.25
    return lesser_cursed, greater_cursed


def enchant_and_attack(target_health, damage, weapon):
    enchanted_damage = damage + 10
    new_health = target_health - enchanted_damage
    enchantedanted_weapon = "enchanted " + weapon
    return enchantedanted_weapon, new_health