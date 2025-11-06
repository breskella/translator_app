import time

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

def translate(text, decode=False, level="easy"):
    result = ""
    for ch in text:
        if not decode:
            if level == "easy":
                result += "z" if ch.lower() in "aeiou" else ch
            elif level == "medium":
                result += chr(ord(ch) + 1) if ch.isalpha() else ch
            else:
                result += "*" if ch.isalpha() else ch
        else:
            if level == "easy":
                result += "a" if ch == "z" else ch
            elif level == "medium":
                result += chr(ord(ch) - 1) if ch.isalpha() else ch
            else:
                result += "#" if ch == "*" else ch
    return result

def main():
    print(Colors.BOLD + Colors.CYAN + "\n💬 Welcome to Smart Translator! 💬" + Colors.END)

    while True:
        # 🔹 المستخدم لازم يدخل E أو D فقط
        while True:
            mode = input("\nDo you want to (E)ncode or (D)ecode? ").strip().lower()
            if mode in ["e", "d"]:
                break
            print(Colors.RED + "❌ Invalid choice! Please enter only 'E' or 'D'." + Colors.END)

        decode = (mode == "d")

        print("\nChoose difficulty: 1=Easy, 2=Medium, 3=Hard")
        level_choice = input("Enter 1, 2, or 3: ")

        if level_choice == "1":
            level = "easy"
        elif level_choice == "2":
            level = "medium"
        elif level_choice == "3":
            level = "hard"
        else:
            print(Colors.YELLOW + "⚠️ Invalid level! Defaulting to Easy." + Colors.END)
            level = "easy"

        phrase = input("\nEnter your phrase: ")
        print(Colors.GREEN + "\nTranslating..." + Colors.END)
        time.sleep(0.7)

        result = translate(phrase, decode, level)
        print(Colors.BOLD + f"\n✅ Result: {Colors.CYAN}{result}{Colors.END}")

        again = input(Colors.YELLOW + "\nTry again? (y/n): " + Colors.END).lower()
        if again != "y":
            print(Colors.GREEN + "\nThanks for using Smart Translator! 👋\n" + Colors.END)
            break

if __name__ == "__main__":
    main()
