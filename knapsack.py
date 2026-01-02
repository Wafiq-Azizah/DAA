items = [
    ("Tabung Oksigen Portable", 15, 35),
    ("Defibrillator", 8, 32),
    ("Kursi Roda", 12, 28),
    ("Stretcher Lipat", 10, 30),
    ("Timbangan Digital", 7, 29),
    ("Termometer Digital", 1, 18),
    ("Masker Medis (box)", 0.8, 20),
    ("Lampu Operasi Portable", 6, 25),
    ("Kotak P3K", 3, 15),
    ("Cairan Infus", 2, 17)
]

capacity = 30
best_profit = 0
best_combo = []
current_combo = []

def bt(i, weight, profit):
    global best_profit, best_combo

    if weight > capacity:
        return  # PRUNING: stop jika melebihi kapasitas

    if i == len(items):
        if profit > best_profit:
            best_profit = profit
            best_combo = current_combo.copy()
        return

    # Pilih item
    current_combo.append(items[i][0])
    bt(i+1, weight + items[i][1], profit + items[i][2])
    current_combo.pop()

    # Tidak pilih item
    bt(i+1, weight, profit)

bt(0, 0, 0)

# Hitung total berat dari kombinasi terbaik
total_weight = sum(it[1] for it in items if it[0] in best_combo)

print("Skor Maksimum:", best_profit)
print("Item Terpilih:", best_combo)
print("Total Berat:", total_weight, "kg")
