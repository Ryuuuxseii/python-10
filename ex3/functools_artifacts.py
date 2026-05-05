import functools
import operator
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:

    if not spells:
        return 0

    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }

    if operation not in ops:
        raise ValueError(f"Operation unknown: {operation}")

    return functools.reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:

    fire_ench = functools.partial(base_enchantment, power=50, element="fire")
    ice_ench = functools.partial(base_enchantment, power=50, element="ice")
    wind_ench = functools.partial(base_enchantment, power=50, element="wind")

    return {
        "fire": fire_ench,
        "ice": ice_ench,
        "wind": wind_ench
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def base_spell(spell: Any) -> str:
        return "Unknown spell type!!"

    @base_spell.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @base_spell.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @base_spell.register(list)
    def _(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return base_spell


if __name__ == "__main__":
    print("Testing spell reducer...")
    spell_powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spell_powers, 'add')}")
    print(f"Product: {spell_reducer(spell_powers, 'multiply')}")
    print(f"Max: {spell_reducer(spell_powers, 'max')}")

    print("\nTesting memoized fibonacci...")
    for n in [0, 1, 10, 15]:
        print(f"Fib({n}): {memoized_fibonacci(n)}")

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(1337))
    print(dispatcher("fireball"))
    print(dispatcher([1, 4, 5]))
    print(dispatcher(12.5))

    print("\nTesting partial enchanter...")

    def base_effect(target: str, power: int, element: str):
        print(f"Effect: {element.capitalize()} surge on {target} "
              f"({power} power)")

    enchant_menu = partial_enchanter(base_effect)
    enchant_menu["fire"]("the training dummy")
    enchant_menu["ice"]("the frozen lake")
    enchant_menu["wind"]("the falling leaves")
