# Implementasi 0/1 Knapsack Backtracking - Dataset Medis Baru
def solve_knapsack():
    items = ["Oksigen", "Defibrillator", "Kursi Roda", "Stretcher", "Timbangan", 
             "Termo", "Masker", "Lampu", "P3K", "Infus"]
    weights = [15, 8, 12, 10, 7, 1, 0.8, 6, 3, 2]
    profits = [35, 32, 28, 30, 29, 18, 20, 25, 15, 17]
    M = 30
    n = len(items)
    
    max_profit = 0
    best_comb = []

    def backtrack(idx, current_w, current_p, selected):
        nonlocal max_profit, best_comb
        if current_w > M: return  # Pruning (B)
        
        if idx == n:
            if current_p > max_profit:
                max_profit = current_p
                best_comb = list(selected)
            return

        # Ambil Item (x=1)
        selected.append(items[idx])
        backtrack(idx + 1, current_w + weights[idx], current_p + profits[idx], selected)
        selected.pop()

        # Tidak Ambil Item (x=0)
        backtrack(idx + 1, current_w, current_p, selected)

    backtrack(0, 0, 0, [])
    
    print(f"--- Output Program ---")
    print(f"Nilai Maksimum: {max_profit}")
    print(f"Daftar item terpilih: {', '.join(best_comb)}")
    print(f"Total berat: {sum([weights[items.index(i)] for i in best_comb])} kg")

solve_knapsack()