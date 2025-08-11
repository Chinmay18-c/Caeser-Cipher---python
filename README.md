# 🗝️ Caesar Cipher in Python

A simple yet colorful **Caesar Cipher** encryption and decryption program written in Python.  
This is based on the classic substitution cipher and styled with the [`colorama`](https://pypi.org/project/colorama/) module for a better terminal experience.

---

## 📜 About the Project
The Caesar Cipher is one of the earliest known encryption techniques.  
It works by shifting letters in the alphabet by a fixed number of positions.  
For example, with a shift of `3`:
```
A → D  
B → E  
C → F  
```

This program lets you:
- **Encrypt** messages  
- **Decrypt** messages  
- Choose your own shift number  
- Enjoy colorful output in the terminal  

---

## 🎯 Features
- Works for **both encode and decode** modes
- Handles shifts greater than the alphabet length
- Keeps spaces and symbols unchanged
- ASCII art logo at startup
- Color-coded output using `colorama`

---

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/caesar-cipher-python.git
cd caesar-cipher-python
```

2. **Install dependencies**
```bash
pip install colorama
```

3. **Run the program**
```bash
python main.py
```

---

## 🖼️ Preview

Example run:
```
Type 'encode' to encrypt, type 'decode' to decrypt:
encode
Type your message:
hello world
Type the shift number:
5
Here is your encoded result: mjqqt btwqi
```

---

## 📂 File Structure
```
.
├── main.py              # Main Caesar Cipher program
├── caeserCipherLogo.py  # ASCII art logo
└── README.md            # Project documentation
```

---

## 🔧 Customization
- Edit `caeserCipherLogo.py` to change the startup logo  
- Change colors in `main.py` by modifying `Fore.COLORNAME` values

---

## 📜 License
This project is open source and available under the [MIT License](LICENSE).

---

💡 **Tip:** Try different shift values to see how your message changes!
