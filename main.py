import sys
import time
import winsound 
from morse_logic import MorseAutomaton


automaton = MorseAutomaton()

def play_sound(morse_string):
    """Plays beeps: Dot=200ms, Dash=600ms, freq=700Hz"""
    print("Playing sound...")
    for symbol in morse_string:
        if symbol == '.':
            winsound.Beep(700, 200) 
        elif symbol == '-':
            winsound.Beep(700, 600) 
        elif symbol == ' ':
            time.sleep(1.0) 
        elif symbol == '/':
            time.sleep(2.0) 

def decode_sentence():
    """Handles Morse -> English Translation logic."""
    raw_input = input("\nEnter Morse Code (use space for letters, / for words): ")
    
    words = raw_input.split('/')
    translated_sentence = []

    for word in words:
        letters = word.strip().split(' ')
        translated_word = ""
        
        for morse_char in letters:
            if morse_char == "": continue 
            decoded_char = automaton.decode_char(morse_char)
            translated_word += decoded_char
        
        translated_sentence.append(translated_word)

    final_text = " ".join(translated_sentence)
    print(f"\n=========================================")
    print(f"RESULT: {final_text}")
    print(f"=========================================")

def encode_sentence():
    """Handles English -> Morse Translation logic."""
    text_input = input("\nEnter English Text: ")
    

    morse_result = automaton.encode_text(text_input)
    
    print(f"\n=========================================")
    print(f"RESULT: {morse_result}")
    print(f"=========================================")
    
    choice = input("Do you want to hear this? (y/n): ")
    if choice.lower() == 'y':
        play_sound(morse_result)

def main_menu():
    while True:
        print("\n--- MORSE CODE TRANSLATOR (Finite Automata) ---")
        print("1. Translate Morse to English (With Visual Tracking)")
        print("2. Translate English to Morse (With Sound)")
        print("3. Exit")
        
        choice = input("Select an option (1-3): ")
        
        if choice == '1':
            decode_sentence()
        elif choice == '2':
            encode_sentence()
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main_menu()