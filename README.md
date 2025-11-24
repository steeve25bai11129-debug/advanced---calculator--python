# Calculator Pro – Scientific & Programmer with Voice Control

Calculator Pro is a desktop calculator application built with Python and Tkinter.  
It combines a scientific calculator, a programmer calculator, and basic voice control so you can perform operations using both mouse/keyboard and speech.

---

## Features

- **Scientific Calculator**
  - Basic arithmetic: addition, subtraction, multiplication, division
  - Power and root: exponentiation, square, square root
  - Trigonometric functions: sin, cos, tan (in degrees)
  - Logarithm: log base 10
  - Percentage and sign toggle (+/−)
  - π constant button
  - Backspace, clear, and result copy
  - Calculation history panel

- **Programmer Calculator**
  - Live conversion between:
    - HEX (hexadecimal)
    - DEC (decimal)
    - OCT (octal)
    - BIN (binary)
  - Input in any selected base
  - Bitwise operations: NOT, left shift (<<), right shift (>>)
  - Hex-digit input (A–F)
  - Clear and simple backspace

- **Voice Control**
  - Start/stop continuous listening from the GUI
  - Speak arithmetic commands such as:
    - “add 5 and 3”
    - “minus 10 4”
    - “multiply 7 and 8”
    - “divide 20 by 5”
  - Scientific commands:
    - “square 9”
    - “square root 16”
    - “sine 30”
    - “cosine 60”
  - Programmer voice conversions:
    - “convert 10 to binary”
    - “convert 255 to hex”
  - Button to speak out the current result/value

- **UI / Themes**
  - Tabbed interface: **Scientific** and **Programmer**
  - Dark and Neon color schemes defined in code
  - Non‑resizable, fixed window with modern styling

---

## Requirements

- Python 3.x
- The following Python packages:
  - `tkinter` (usually included with standard Python on most platforms)
  - `speech_recognition`
  - `pyttsx3`
  - `pyperclip` (optional; used for “Copy” button, falls back to clipboard methods)
  - `pyaudio` or another microphone backend for `speech_recognition`

Install dependencies with:

