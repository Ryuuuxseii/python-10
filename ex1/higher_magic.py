from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combiner(*args):
        return (spell1(*args), spell2(*args))
    return combiner


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:

    def amplifier(target: str, power: int):
        return base_spell(target, power * multiplier)

    return amplifier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional(*args):
        if condition(*args):
            return spell(*args)
        return "Spell fizzled"
    return conditional


def spell_sequence(spells: list[Callable]) -> Callable:

    def sequence(*args):
        return [spell(*args) for spell in spells]

    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} HP"


def heal(target: str, power: int):
    return f"Heal restores {target} for {power} HP"


def main():

    print("Testing spell combiner...")

    try:
        combined_spell = spell_combiner(fireball, heal)
        values = combined_spell("Dragon", 25)
        result = ""
        i = 0
        while i < len(values):
            result += f"{values[i]}"
            if i < len(values) - 1:
                result += ", "
            i += 1
        print(f"Combined spell result: {result}")
    except TypeError as error:
        print(error)

    print("\nTesting power amplifier...")

    try:
        mega_fireball = power_amplifier(fireball, 3)
        print(f"Original: \"{fireball('Dragon', 10)}\", "
              f"Amplified: \"{mega_fireball('Dragon', 10)}\"")
    except TypeError as error:
        print(error)

    print("\nTesting conditional_caster...")

    def condition(target: str, power: int):
        return target == "Troll"
    try:
        conditional = conditional_caster(condition, fireball)
        print(conditional("Troll", 10))
        print(conditional("Dragon", 10))
    except TypeError as error:
        print(error)

    print("\nTesting spell sequence...")

    try:
        sequence = spell_sequence([fireball, heal])
        print(sequence("Dragon", 10))
    except TypeError as error:
        print(error)


if __name__ == "__main__":
    main()
