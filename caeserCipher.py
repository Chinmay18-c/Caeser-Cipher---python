from colorama import Fore, Style, init
from caeserCipherLogo import logo

# Initialize colorama for Windows compatibility
init(autoreset=True)

alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def encrypt(original_text, shift_amount):
    cipher_text = ""
    for letter in original_text:
        if letter in alphabet:
            shifted_position = (alphabet.index(letter) + shift_amount) % len(alphabet)
            cipher_text += alphabet[shifted_position]
        else:
            cipher_text += letter
    print(Fore.GREEN + f"Here is your encoded result: {cipher_text}")

def decrypt(original_text, shift_amount):
    cipher_text = ""
    for letter in original_text:
        if letter in alphabet:
            shifted_position = (alphabet.index(letter) - shift_amount) % len(alphabet)
            cipher_text += alphabet[shifted_position]
        else:
            cipher_text += letter
    print(Fore.CYAN + f"Here is your decoded result: {cipher_text}")


should_continue = True

while should_continue:
    direction = input(Fore.MAGENTA + "Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input(Fore.BLUE + "Type your message:\n").lower()
    shift = int(input(Fore.YELLOW + "Type the shift number:\n"))

    if direction == "encode":
        encrypt(text, shift)
    elif direction == "decode":
        decrypt(text, shift)
    else:
        print(Fore.RED + "Type a valid direction!")

    conti = input(Fore.MAGENTA + "Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if conti == "no":
        print(Fore.RED + "Goodbye!")
        should_continue = False
