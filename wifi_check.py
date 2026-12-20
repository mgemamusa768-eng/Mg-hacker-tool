import re

print("=== WIFI PASSWORD CHECKER ===")
password = input("Weka password ya WiFi yako kuangalia nguvu yake: ")

score = 0
maelezo = []

if len(password) >= 8:
    score += 2
else:
    maelezo.append("❌ Fupi sana! Inatakiwa angalau herufi 8")

if re.search(r"[A-Z]", password):
    score += 1
else:
    maelezo.append("❌ Ongeza herufi KUBWA (A-Z)")

if re.search(r"[a-z]", password):
    score += 1
else:
    maelezo.append("❌ Ongeza herufi ndogo (a-z)")

if re.search(r"[0-9]", password):
    score += 1
else:
    maelezo.append("❌ Ongeza namba (0-9)")

if re.search(r"[!@#$%^&*]", password):
    score += 1
else:
    maelezo.append("❌ Ongeza alama (!@#$)")

print("\n--- Matokeo ---")
if score >= 6:
    print("✅ IMARA SANA! Hakuna mtu anaweza kuihack kirahisi")
elif score >= 4:
    print("⚠️ YA KAWAIDA - Ongeza nguvu kidogo")
else:
    print("🚨 DHAIFU SANA! Badilisha haraka, mtu anaweza kuihack!")

for m in maelezo:
    print(m)
