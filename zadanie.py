def enchant_and_attack(target_health, damage, weapon):
    enchanted_damage = damage + 10
    new_health = target_health - enchanted_damage
    enchantedanted_weapon = "enchanted " + weapon
    return enchantedanted_weapon, new_health