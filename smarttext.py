
 import re

def analyser_texte(texte):
    mots = re.findall(r"\b[\w'-]+\b", texte)
    phrases = re.findall(r"[.!?]+", texte)

    statistiques = {
        "Mots": len(mots),
        "Caracteres": len(texte),
        "Caracteres sans espaces": len(texte.replace(" ", "")),
        "Phrases": len(phrases)
    }

    return statistiques


def main():
    print("===== SMARTTEXT =====")
    texte = input("Entre ton texte : ")

    resultats = analyser_texte(texte)

    print("\n--- RESULTATS ---")
    for nom, valeur in resultats.items():
        print(f"{nom} : {valeur}")


if __name__ == "__main__":
    main()
