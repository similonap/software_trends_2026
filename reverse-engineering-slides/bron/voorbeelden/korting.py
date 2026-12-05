import sys


def bereken_korting(punten, code):
    korting = 0
    if punten > 100:
        korting += 10
    if code == "AP-2026":
        korting += 25
    return korting


if __name__ == "__main__":
    print(f"Noor krijgt {bereken_korting(int(sys.argv[1]), sys.argv[2])}% korting")
