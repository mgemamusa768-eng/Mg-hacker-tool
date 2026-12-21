import socket

print("="*40)
print("  PORT SCANNER - Angalia milango")
print("="*40)
print("Tumia kwa kifaa chako mwenyewe tu!")
print()

host = input("Weka IP au website (mf: 127.0.0.1 au google.com): ")

ports = [21, 22, 23, 80, 443, 8080, 3306, 8081]
print(f"\nNaanza kuscan {host}...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((host, port))
        if result == 0:
            print(f"Port {port} - WAZI ✅")
        else:
            print(f"Port {port} - IMEFUNGWA ❌")
    except:
        print(f"Port {port} - Imeshindwa")
    s.close()

print("\nImemaliza! Karibu tena MG!")
input("Bonyeza Enter kurudi...")
