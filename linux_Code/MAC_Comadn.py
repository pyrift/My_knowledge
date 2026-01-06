import re

# Kichik OUI namunasi (haqiqiy ma'lumotlar ko'proq bo'lishi mumkin)
OUI_DATABASE = {
    "C2DBCB": "Unknown (Locally Administered or Private)",
    "001A2B": "Example Corp",
    "A45E60": "Samsung Electronics",
    "ACDE48": "Google, Inc.",
    "001B44": "Intel Corporate",
    # Ko'proq OUI qo'shishingiz mumkin
}

def get_vendor_from_mac(mac):
    # MAC ni tozalash va OUI ni ajratish
    clean_mac = re.sub(r'[^0-9A-Fa-f]', '', mac)[:6].upper()
    if len(clean_mac) < 6:
        return "Noto'g'ri MAC manzil"
    return OUI_DATABASE.get(clean_mac, "OUI topilmadi (Bazada yo'q)")

def get_mac_address():
    while True:
        mac = input("MAC manzilini kiriting (masalan, 00:1A:2B:3C:4D:5E): ").strip()
        if re.match(r'^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$', mac):
            return mac
        else:
            print("Noto'g'ri format! Qayta kiriting.")

# Asosiy qism
mac = get_mac_address()
vendor = get_vendor_from_mac(mac)
print(f"Siz kiritgan MAC: {mac}")
print(f"Qurilma ishlab chiqaruvchisi: {vendor}")