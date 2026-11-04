def insertion_sort(arr):
    n = len(arr)
    print("Ausgangsliste:", arr)
    print("-" * 40)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        print(f"Runde {i}:")
        print(f"  key = {key} (Element an Position {i})")

        # Verschiebe größere Elemente nach rechts
        while j >= 0 and arr[j] > key:
            print(f"    Vergleiche arr[{j}] = {arr[j]} mit key = {key}")
            print(f"      → Verschiebe {arr[j]} nach rechts")
            arr[j + 1] = arr[j]
            j -= 1

        # Einfügen des key an die richtige Position
        print(f"  Setze key an Position {j + 1}")
        arr[j + 1] = key

        print("  Ergebnis nach Runde:", arr)
        print("-" * 40)

    return arr

# Beispiel-Aufruf
daten = [64, 34, 25, 12, 22, 11, 90]
sortiert = insertion_sort(daten)
print("Sortierte Liste:", sortiert)
