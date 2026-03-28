# 🔤 Morse Code Translator (Finite Automata + GUI)

A complete **Morse Code Translator** built in Python using **Finite Automata (Binary Tree Traversal)**.
The project includes both:

* 🖥️ **Command Line Interface (CLI)**
* 🎨 **Modern GUI Application (PyQt6)**

It supports encoding, decoding, **visual state tracking**, and **audio playback of Morse signals**.

---

## 🚀 Features

### 🔁 Translation

* Morse → English
* English → Morse

### 🧠 Finite Automata Logic

* Binary Tree implementation
* `.` → Left traversal
* `-` → Right traversal
* Accurate state-based decoding

### 👀 Visual State Tracking

* Step-by-step traversal logs
* Shows how automaton processes each symbol

### 🔊 Audio Playback

* Morse code converted to sound
* Dot: short beep (200ms)
* Dash: long beep (600ms)

### 🎨 GUI (PyQt6)

* Clean modern interface
* Real-time translation
* Copy to clipboard
* Scrollable logs
* Status bar feedback

---

## 📁 Project Structure

```id="tree1"
Morse-Code-Translator/
│
├── main.py              # CLI version
├── gui.py               # PyQt6 GUI application
├── morse_logic.py       # Finite Automaton implementation
│
├── images/
│   ├── menu.png
│   ├── encode.png
│   ├── decode.png
│   ├── gui.png
│
└── README.md
```

---

## ⚙️ Requirements

* Python 3.x
* PyQt6
* Windows OS (for `winsound` audio)

Install dependencies:

```bash id="inst1"
pip install PyQt6
```

---

## ▶️ How to Run

### 🖥️ Run CLI Version

```bash id="run1"
python main.py
```

### 🎨 Run GUI Version

```bash id="run2"
python gui.py
```

---

## 🖥️ CLI Usage

```id="menu1"
--- MORSE CODE TRANSLATOR (Finite Automata) ---
1. Translate Morse to English (With Visual Tracking)
2. Translate English to Morse (With Sound)
3. Exit
```

---

## 🎨 GUI Features

* Input text or Morse code
* Click:

  * **Translate to English**
  * **Translate to Morse**
* View:

  * Output result
  * Automaton logs
* Extras:

  * 🔊 Play audio
  * 📋 Copy result
  * ✖ Clear fields

---

## 📸 Output Screenshots

### 🔤 Encoding Example

![Encode](images/encode.png)

### 🔡 Decoding Example

![Decode](images/decode.png)

---

## 🧠 How It Works

### Finite Automaton (Binary Tree)

* Root = Start state
* Dot (`.`) → move **left**
* Dash (`-`) → move **right**
* Each final node stores a character

Example:

* `.-` → A
* `...` → S

---

## 🔊 Sound Mapping

| Symbol | Meaning    | Duration |
| ------ | ---------- | -------- |
| `.`    | Dot        | 200 ms   |
| `-`    | Dash       | 600 ms   |
| Space  | Letter gap | 1 sec    |
| `/`    | Word gap   | 2 sec    |

---

## 💡 Key Highlights

* Combines **Data Structures + Automata Theory**
* Real-world implementation of **tree traversal**
* Includes both **CLI and GUI** versions
* Demonstrates **threading (audio playback)** in GUI
* Clean separation of logic (`morse_logic.py`)

---

## ⚠️ Limitations

* Audio works only on Windows (`winsound`)
* Supports:

  * A–Z
  * 0–9
* No punctuation support (yet)

---

## 🚀 Future Improvements

* Cross-platform audio (use `playsound` or `pyaudio`)
* Add punctuation support
* Export results to file
* Web version (React + Django API)
* Dark mode toggle for GUI

---

## 👨‍💻 Author

**Abdul Karim Hasan**

---

## ⭐ Support

If you found this project useful, give it a ⭐ on GitHub!
