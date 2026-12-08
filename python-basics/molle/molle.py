print ("Benvenuto nel calcolatore di rigidezza molle")
scelta = int(input("Cosa vuoi fare?\n"
                    "1. Calcolare la rigidezza da valori\n"
                    "2. Calcolare Forza elastica da deltax e K\n"))

if scelta == 1:
    G = int(input("Inserisci il valore di G [N/mm²]: "))
    d = float(input("Inserisci il valore di d [mm]: ").strip().replace(",", "."))
    Dm = float(input("Inserisci il valore di Diametro medio [mm]: ").strip().replace(",", "."))
    n = float(input("Inserisci il numero di spire attive: ").strip().replace("," , "."))
    K = (G * d**4) / (8 * Dm**3 * n)
    print(f"Il valore di K è: {K:.3f}")

if scelta == 2:
    deltax = float(input("Inserisci il valore di deltax [mm]: ").strip().replace(",", "."))
    K = float(input("Inserisci il valore di K [N/mm]: ").strip().replace(",", "."))
    F = K * deltax
    print(f"Il valore della forza elastica è: {F:.2f} N")