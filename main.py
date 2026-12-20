import banner
import random
import string
import socket
import urllib.request
while True:
    print("\n--- MG HACKER TOOL ---")
    print("1.Angalia IP yangu")
    print("2.Angalia nguvu ya password")
    print("3.Tengeneza password imara")
    print("4.Angalia kama website iko hai")
    print("5.Toka")
    chagua = input("\nMG,chagua namba:")
    if chagua == "1":
        try:
            ip_yangu = urllib.request.urlopen("https://api.ipify.org").read().decode()
            print(f"🌐 IP yako ya mtandao ni: {ip_yangu}")
            print(f"💻 Jina la kompyuta yako ni: {socket.gethostname()}")
        except:
            print("❌ Huna mtandao! Washa data kwanza")
    elif chagua == "2":
        password = input("Weka password yako: ")
        if len(password) >= 8:
            print("✅ Password IMARA! Ndefu")
        else:
            print("❌ Password DHAIFU! Fupi sana")
    elif chagua == "3":
        herufi = string.ascii_letters + string.digits + "!@#$%^&*"
        password_mpya = "".join(random.choice(herufi) for i in range(12))
        print(f"🔑 Password yako mpya ni: {password_mpya}")
    elif chagua == "4":
        site = input("Weka jina la website (mfano google.com): ")
        try:
            ip = socket.gethostbyname(site)
            print(f"✅ {site} IKO HAI! IP yake ni {ip}")
        except:
            print(f"❌ {site} IMEKUFA au haipo!")
    elif chagua == "5":
        print("Sawa MG,Karibu tena!")
        break
    else:
        print("Chagua 1 hadi 5 tu!")
