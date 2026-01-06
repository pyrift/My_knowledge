# import phonenumbers
# from phonenumbers import geocoder, carrier
#
#
# def check_phone_number():
#     # Foydalanuvchidan telefon raqamini kiritishni so'rash
#     # (+998 kabi xalqaro kod bilan kiritish tavsiya etiladi)
#     phone_number_str = input("Iltimos, tekshirmoqchi bo'lgan telefon raqamini kiriting (masalan, +998991234567): ")
#
#     if not phone_number_str:
#         print("Raqam kiritilmadi. Jarayon tugatildi.")
#         return
#
#     try:
#         # 1. Raqamni tahlil qilish (Parsing the number)
#         # Agar xalqaro kod bo'lmasa, 'UZ' kabi davlat kodini ikkinchi argument sifatida kiritish mumkin
#         parsed_number = phonenumbers.parse(phone_number_str)
#
#         # 2. Raqamning haqiqiyligini tekshirish (Validating the number)
#         is_valid = phonenumbers.is_valid_number(parsed_number)
#         is_possible = phonenumbers.is_possible_number(parsed_number)
#
#         print("\n--- Tekshirish Natijalari ---")
#         print(f"Kiritilgan raqam: {phone_number_str}")
#         print(f"Raqam to'g'ri formatdami (Valid): {is_valid}")
#         print(f"Raqam mumkin bo'lgan formatdami (Possible): {is_possible}")
#
#         if is_valid:
#             # 3. Joylashuv (Davlat/Hudud)
#             # 'uz' - o'zbek tili uchun, 'en' - ingliz tili uchun
#             country_location = geocoder.description_for_n           umber(parsed_number, "uz")
#             print(f"Raqamga tegishli joylashuv: {country_location}")
#
#             # 4. Telekom Operatorini aniqlash
#             service_provider = carrier.name_for_number(parsed_number, "uz")
#             print(f"Telekom Operator: {service_provider}")
#
#             # 5. Xalqaro format (E.164)
#             international_format = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
#             print(f"Xalqaro format (E.164): {international_format}")
#
#         else:
#             print("\n⚠️ Kiritilgan raqam formati noto'g'ri yoki haqiqiy emas.")
#
#     except phonenumbers.NumberParseException as e:
#         # Agar raqamni tahlil qilishda xatolik bo'lsa
#         print(f"\n❌ Xatolik yuz berdi: Raqamni tahlil qilib bo'lmadi. Detal: {e}")
#         print("Iltimos, raqamni xalqaro formatda (+DavlatKodi) kiritganingizga ishonch hosil qiling.")
#
#
# # Funksiyani ishga tushirish
# check_phone_number()