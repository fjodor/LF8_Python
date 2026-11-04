def selection_sort(arr):
    n = len(arr)
    print(f"Start: {arr}")

    for i in range(n):
        min_index = i
        print(f"\n--- Runde {i+1} ---")
        print(f"Suche Minimum im Bereich arr[{i}:{n}]")

        # Minimum im unsortierten Bereich finden
        for j in range(i + 1, n):
            print(f"Vergleiche arr[{j}] = {arr[j]} mit aktuellem Minimum arr[{min_index}] = {arr[min_index]}")
            if arr[j] < arr[min_index]:
                min_index = j
                print(f"→ Neues Minimum gefunden: arr[{min_index}] = {arr[min_index]}")

        # Tauschen
        print(f"Tausche arr[{i}] = {arr[i]} mit arr[{min_index}] = {arr[min_index]}")
        arr[i], arr[min_index] = arr[min_index], arr[i]

        print(f"Liste nach Durchlauf {i+1}: {arr}")

    print(f"\nFertig sortiert: {arr}")
    return arr


# Beispiel
daten = [64, 34, 25, 12, 22, 11, 90]
selection_sort(daten)
