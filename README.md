# VibeLights – Arduino RGB Lighting System  
**Board:** Arduino Uno  
**Simulation / Demo Link:** https://wokwi.com/projects/420231754579421185  

---

## 🧠 Introduction
VibeLights is an advanced RGB lighting system designed to offer **customizable lighting experiences**.  
Users can control LED colors and transitions through multiple modes, creating tailored environments for **parties, focus, or relaxation**.

---

## ⚙️ Components
1. Arduino Uno  
2. RGB LED  
3. 4x4 Keypad  
4. I2C LCD Display (16x2)  
5. 3 Potentiometers (manual RGB control)  
6. Resistors  
7. Breadboard  
8. Jumper Wires  
9. USB Cable / Power Supply  

---

## 🚩 Problem Statement
Traditional lighting systems lack flexibility and customization, limiting users’ ability to create ideal lighting environments for different activities or moods.

---

## 💡 Proposed Solution
- Offers **five distinct lighting modes**:  
  - Party Mode: Dynamic, random color changes  
  - Focus Mode: Soothing white light variations  
  - Relax Mode: Smooth transitions between calming colors  
  - Disco Mode: Lively, beat-synchronized color effects  
  - Custom Mode: Manual RGB adjustment using potentiometers  
- Provides **interactive control** via keypad and LCD feedback.  
- Allows **personalized lighting** and dynamic transitions to enhance user experience.  

---

## 🧩 Key Functionalities
| Feature | Description |
|---------|-------------|
| 🎨 Multi-mode Control | Party, Focus, Relax, Disco, Custom modes for different lighting effects |
| 🖲️ User Interaction | Keypad to select modes, LCD displays current selection |
| ⚙️ Manual Customization | Adjust RGB values using potentiometers in Custom Mode |
| 💡 Smooth Transitions | Gradual and visually appealing color changes |

---

## 🧰 Libraries / Technologies Used
- Arduino C/C++  
- `Keypad.h`  
- `LiquidCrystal_I2C.h`  
- PWM-based RGB LED control  

