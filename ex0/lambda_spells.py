
def artifact_sorter(artifacts:  list[dict]) -> list[dict]:

    return sorted(artifacts, key=lambda x:  x["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:

    filtered = list(filter(lambda x: x['power'] >= min_power, mages))

    return sorted(filtered, key=lambda x: x['power'], reverse=True)


def spell_transformer(spells:  list[str]) -> list[str]:

    return list(map(lambda x:  f"* {x} *", spells))


def mage_stats(mages:  list[dict]) -> dict:

    max_power = max(mages, key=lambda x:  x['power'])['power']
    min_power = min(mages, key=lambda x:  x['power'])['power']
    all = sum(map(lambda x:  x['power'], mages)) / len(mages)
    avg_power = round(all, 2)

    return {
        'max_power': max_power,
        'min_power': min_power,
        'avg_power': avg_power
    }


if __name__ == "__main__":
    artifacts = [
        {
            "name": "Water Chalice",
            "power": 83,
            "type": "accessory"
        },
        {
            "name": "Crystal Orb",
            "power": 103,
            "type": "focus"
        },
        {
            "name": "Wind Cloak",
            "power": 69,
            "type": "focus"
        },
        {
            "name": "Crystal Orb",
            "power": 96,
            "type": "relic"
        }
        ]
    mages = [
        {
            'name': 'Sage',
            'power': 58,
            'element': 'light'
        },
        {
            'name': 'Jordan',
            'power': 66,
            'element': 'earth'
        },
        {
            'name': 'Morgan',
            'power': 65,
            'element': 'wind'
        },
        {
            'name': 'Jordan',
            'power': 97,
            'element': 'light'
        },
        {
            'name': 'Kai',
            'power': 82,
            'element': 'earth'
        }
        ]
    spells = [
        'earthquake',
        'freeze',
        'meteor',
        'tornado'
        ]

    print("⭐ Testing artifact sorter...\n")
    result = power_filter(artifacts, 70)

    for i in range(len(result) - 1):
        print(f"{result[i]['name']} ({result[i]['power']} power) comes before "
              f"{result[i+1]['name']} ({result[i+1]['power']} power)")

    print("\n⭐ Testing spell transformer...\n")
    st = spell_transformer(spells)
    for p in st:
        print(p, end=" ")

    print("\n\n⭐ Testing mage statistics...\n")
    stats = mage_stats(mages)
    best_mage = max(mages, key=lambda x: x['power'])
    worst_mage = min(mages, key=lambda x: x['power'])

    print(f"{best_mage['name']} has the highest power ({stats['max_power']})")
    print(f"{worst_mage['name']} has the lowest power ({stats['min_power']})")
    print(f"Average power: {stats['avg_power']}")
