//...........VIBE LIGHTS..............

#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <Keypad.h>

// RGB LED Pins
int red_pin = 9;
int green_pin = 10;
int blue_pin = 11;

// Potentiometer Pins
int red_pot = A0;
int green_pot = A1;
int blue_pot = A2;

// Keypad Pins (4x4 Keypad)
const byte ROW_NUM    = 4;  // Four rows
const byte COLUMN_NUM = 4;  // Four columns
char keys[ROW_NUM][COLUMN_NUM] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte pin_rows[ROW_NUM] = {2, 3, 4, 5};
byte pin_column[COLUMN_NUM] = {6, 7, 8, 12};
Keypad keypad = Keypad(makeKeymap(keys), pin_rows, pin_column, ROW_NUM, COLUMN_NUM);

// LCD I2C Pins (typically A4 for SDA and A5 for SCL)
LiquidCrystal_I2C lcd(0x27, 16, 2);  // LCD address 0x27, 16x2 display

const int numModes = 5;
String modes[numModes] = {"1. Party Mode", 
                          "2. Focus Mode", 
                          "3. Relax Mode", 
                          "4. Disco Mode",
                          "5. Custom Mode"};
int selectedMode = -1;  // Variable to store selected mode

void setup() {
  // Setup RGB LED pins as OUTPUT
  pinMode(red_pin, OUTPUT);     
  pinMode(green_pin, OUTPUT);   
  pinMode(blue_pin, OUTPUT);    

  // Initialize serial communication
  Serial.begin(9600);         
  
  // Initialize the LCD
  lcd.begin(16, 2);  
  lcd.backlight();  // Turn on the backlight

  // Display the menu on the LCD
  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Welcome to");
  lcd.setCursor(0,1);
  lcd.print("...VIBE LIGHTS...");
  delay(1000);
  displayMenu();
}

void loop() {
  // Main loop
  char key = keypad.getKey();  // Check if a key is pressed
  
  if (key) {
    // Check if the key pressed is a number between 1 and 5
    if (key >= '1' && key <= '5') {
      selectedMode = key - '0';  // Convert char to integer
      lcd.clear();
      lcd.setCursor(0,0);
      lcd.print(modes[selectedMode - 1]);
      lcd.setCursor(0,1);
      lcd.print("Enter * to exit");
      delay(1000);  // Wait for user to read the mode
      
      switch (selectedMode) {
        case 1: partymode(); break;  // Change colors dynamically
        case 2: focusmode(); break;  // Transition between focus colors
        case 3: relaxmode(); break;  // Change colors to relaxing whites
        case 4: discomode(); break;  // Change contrast colors simulating a beat effect
        case 5: custommode(); break;  // Set user choice color from POTs
      }
      displayMenu();  // Re-display the menu after exiting the mode
    } else {
      lcd.clear();
      lcd.print("Invalid choice. ");
      delay(500);
      lcd.print("Enter a valid choice.");
      delay(1000);  // Display invalid message for a while
      displayMenu();  // Re-display the menu
    }
  }
  
  delay(100);
}

void displayMenu() {
  // Display the menu options on the LCD
  lcd.clear();
  lcd.print("VIBE MODES:");
  for (int i = 0; i < numModes; i++) {
    lcd.setCursor(0, 1);  // Move cursor to the second line
    lcd.print(modes[i]);
    delay(1000);
  }
  lcd.clear();
  lcd.print("Select Mode:");
  delay(700);
}

void partymode() {
  while (true) {
    // Cycle through random RGB colors
    int redVal = random(0, 255);
    int greenVal = random(0, 255);
    int blueVal = random(0, 255);

    analogWrite(red_pin, redVal);
    analogWrite(green_pin, greenVal);
    analogWrite(blue_pin, blueVal);

    // Check for keypress to exit Party Mode
    char key = keypad.getKey();
    if (key == '*') {
      lcd.clear();
      lcd.setCursor(0,0);
      lcd.println("Exiting ");
      lcd.setCursor(0,1);
      lcd.println("Party Mode......");
      delay(1000);  // Show exit message for a second
      break;
    }

    delay(500);  // 500 milliseconds delay for smooth transitions
  }
}

void focusmode() {
  while (true) {
    // Vary the intensity of red, green, and blue around the base color (255) to create varying whites
    int redVal = random(150, 255);   
    int greenVal = random(150, 255); 
    int blueVal = random(150, 255);  

    analogWrite(red_pin, redVal);
    analogWrite(green_pin, greenVal);
    analogWrite(blue_pin, blueVal);

    delay(500);  // Display each color variation for a while

    // Check for keypress to exit Relax Mode
    char key = keypad.getKey();
    if (key == '*') {
      lcd.clear();
      lcd.setCursor(0,0);
      lcd.println("Exiting ");
      lcd.setCursor(0,1);
      lcd.println("relax Mode......");
      delay(1000);  // Show exit message for a second
      return;
    }
  }
}

void relaxmode() {
  int transitionDelay = 50;  // Slow transition speed
  int colors[3][3] = {
    {0, 255, 0},   // Green
    {0, 0, 255},   // Blue
    {255, 255, 0}  // Amber
  };

  while (true) {
    for (int i = 0; i < 3; i++) {
      for (int j = 0; j < 256; j++) {
        int redVal = map(j, 0, 255, colors[i][0], colors[(i + 1) % 3][0]);
        int greenVal = map(j, 0, 255, colors[i][1], colors[(i + 1) % 3][1]);
        int blueVal = map(j, 0, 255, colors[i][2], colors[(i + 1) % 3][2]);
        analogWrite(red_pin, redVal);
        analogWrite(green_pin, greenVal);
        analogWrite(blue_pin, blueVal);
        delay(transitionDelay);

        // Check for keypress to exit Focus Mode
        char key = keypad.getKey();
        if (key == '*') {
          lcd.clear();
          lcd.setCursor(0,0);
          lcd.println("Exiting ");
          lcd.setCursor(0,1);
          lcd.println("focus Mode......");
          delay(1000);  // Show exit message for a second
          return;
        }
      }
    }
  }
}

void discomode() {
  while (true) {
    // Simulate a high-speed disco effect with random colors
    int redVal = random(0, 2) * 255;
    int greenVal = random(0, 2) * 255;
    int blueVal = random(0, 2) * 255;

    analogWrite(red_pin, redVal);
    analogWrite(green_pin, greenVal);
    analogWrite(blue_pin, blueVal);

    delay(100);  // 100ms for the "beat" effect

    // Check for keypress to exit Disco Mode
    char key = keypad.getKey();
    if (key == '*') {
      lcd.clear();
      lcd.setCursor(0,0);
      lcd.println("Exiting ");
      lcd.setCursor(0,1);
      lcd.println("disco Mode......");
      delay(1000);  // Show exit message for a second
      return;
    }
  }
}

void custommode() {
  while (true) {
    // Read potentiometer values and map them to the range of 0-255
    int redVal = analogRead(red_pot) * 255.0 / 1024.0;
    int greenVal = analogRead(green_pot) * 255.0 / 1024.0;
    int blueVal = analogRead(blue_pot) * 255.0 / 1024.0;

    analogWrite(red_pin, redVal);
    analogWrite(green_pin, greenVal);
    analogWrite(blue_pin, blueVal);

    delay(500);  // Delay for smooth transitions

    // Check for keypress to exit Custom Mode
    char key = keypad.getKey();
    if (key == '*') {
      lcd.clear();
      lcd.setCursor(0,0);
      lcd.println("Exiting ");
      lcd.setCursor(0,1);
      lcd.println("custom Mode......");
      delay(1000);  // Show exit message for a second
      return;
    }
  }
}
