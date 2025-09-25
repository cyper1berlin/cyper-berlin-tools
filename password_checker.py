# ============================================================
# Password Strength Checker | فاحص قوة الباسورد
# ============================================================
# EN: This script checks the strength of a given password.
# AR: السكريبت ده بيفحص قوة أي باسورد مدخل.
# ============================================================

import re  # EN: Regular expressions module | AR: مكتبة للتعامل مع البحث داخل النصوص

# ------------------------------------------------------------
# EN: Function to evaluate password strength
# AR: دالة لتقييم قوة الباسورد
# ------------------------------------------------------------
def check_password_strength(password):
    strength = 0   # EN: score counter | AR: عداد للنقاط
    remarks = ""   # EN: message to return | AR: الرسالة الراجعة للمستخدم

    # --------------------------------------------------------
    # EN: Check length >= 8
    # AR: التحقق من طول الباسورد (8 حروف فأكثر)
    # --------------------------------------------------------
    if len(password) >= 8:
        strength += 1

    # --------------------------------------------------------
    # EN: Check for digits
    # AR: التحقق من وجود أرقام في الباسورد
    # --------------------------------------------------------
    if re.search(r"\d", password):
        strength += 1

    # --------------------------------------------------------
    # EN: Check for both uppercase and lowercase letters
    # AR: التحقق من وجود حروف كبيرة وصغيرة معًا
    # --------------------------------------------------------
    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        strength += 1

    # --------------------------------------------------------
    # EN: Check for special characters (symbols)
    # AR: التحقق من وجود رموز خاصة مثل @ $ % & ! ?
    # --------------------------------------------------------
    if re.search(r"[@$!%*?&#^()-_+=]", password):
        strength += 1

    # --------------------------------------------------------
    # EN: Final classification
    # AR: التصنيف النهائي حسب عدد نقاط القوة
    # --------------------------------------------------------
    if strength == 4:
        remarks = "Strong 💪 (قوي)"
    elif strength == 3:
        remarks = "Good 🙂 (جيد)"
    elif strength == 2:
        remarks = "Weak 😐 (ضعيف)"
    else:
        remarks = "Very Weak ❌ (ضعيف جدًا)"

    return remarks


# ------------------------------------------------------------
# EN: Optionally, allow checking multiple passwords from a file
# AR: اختيارياً، ممكن تفحص عدة باسوردات من ملف passwords.txt
# ------------------------------------------------------------
def check_passwords_from_file(filename="passwords.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return

    results = []
    for pwd in lines:
        res = check_password_strength(pwd)
        results.append((pwd, res))

    # Save results to file
    out_file = "passwords_report.txt"
    with open(out_file, "w", encoding="utf-8") as fo:
        fo.write("Password Strength Report\n")
        fo.write("========================\n\n")
        for pwd, res in results:
            fo.write(f"Password: {pwd} -> {res}\n")
    print(f"Results saved to {out_file}")


# ------------------------------------------------------------
# EN: Main program: interactive mode or file mode
# AR: وضع التشغيل الرئيسي: تفاعلي أو قراءة من ملف
# ------------------------------------------------------------
if __name__ == "__main__":
    print("Password Strength Checker - Cyper Berlin")
    print("1) Check single password")
    print("2) Check passwords from file (passwords.txt)")
    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        pwd = input("Enter your password: ")
        print("Result:", check_password_strength(pwd))
    elif choice == "2":
        check_passwords_from_file()
    else:
        print("Invalid option. Exiting.")
