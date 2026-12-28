
from doraemon_insurance import Policy, Claim

# Membuat objek nasabah
nobita = Policy("Nobita", 25, 100000000)
shizuka = Policy("Shizuka", 30, 150000000)

# Menghitung premi
print("=== DATA PREMI ASURANSI ===")
print("Premi Nobita:", nobita.hitung_premi())
print("Premi Shizuka:", shizuka.hitung_premi())

# Membuat dua objek klaim
claim1 = Claim(5000000)
claim2 = Claim(3000000)

# Menjumlahkan klaim
total = claim1 + claim2

print()
print("=== TOTAL KLAIM ASURANSI ===")
print("Total Klaim:", total.jumlah)
