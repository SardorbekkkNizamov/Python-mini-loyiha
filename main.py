from tracker import add_expense, get_by_category, get_total, load_expenses


def show_menu() -> None:
    print("\n=== SHAXSIY XARAJATLAR HISOBLAGICHI ===")
    print("1. Yangi xarajat qo'shish")
    print("2. Barcha xarajatlarni ko'rish")
    print("3. Kategoriya bo'yicha jami")
    print("0. Chiqish")


def main() -> None:
    while True:
        show_menu()
        choice = input("Tanlovingiz: ").strip()

        if choice == "1":
            try:
                amount = float(input("Summa: "))
                if amount <= 0:
                    print("Summa 0 dan katta bo'lishi kerak.")
                    continue
            except ValueError:
                print("Iltimos, to'g'rii raaqam kiriting.")
                continue

            category = input("Kategoriya (masalan: Ovqat, Transport, O'qish): ") or "Boshqa"
            note = input("Izoh (ixtiyoriy): ")
            item = add_expense(amount, category, note)
            print(f"Qo'shildi: #{item['id']} | {item['amount']} | {item['category']}")

        elif choice == "2":
            expenses = load_expenses()
            if not expenses:
                print("Hozircha xarajatlar yo'q.")
                continue
            print("\n--- Xarajatlar ro'yxati ---")
            for e in expenses:
                izoh = f" ({e['note']})" if e["note"] else ""
                print(f"#{e['id']} [{e['date']}] {e['category']}: {e['amount']}{izoh}")
            print(f"Jami xarajat: {get_total(expenses)}")

        elif choice == "3":
            expenses = load_expenses()
            by_cat = get_by_category(expenses)
            if not by_cat:
                print("Ma'lumot topilmadi.")
                continue
            print("\n--- Kategoriya bo'yicha ---")
            for cat, total in by_cat.items():
                print(f"{cat}: {total}")
            print(f"Umumiy jami: {get_total(expenses)}")

        elif choice == "0":
            print("Xayr, sog' bo'ling!")
            break

        else:
            print("Noto'g'ri tanlov, qaytadan urinib ko'ring.")


if __name__ == "__main__":
    main()