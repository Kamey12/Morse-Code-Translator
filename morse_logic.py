
class State:
    def __init__(self, name=""):
        self.val = None
        self.left = None
        self.right = None
        self.name = name

class MorseAutomaton:
    def __init__(self):
        self.root = State("Start")
        self.morse_map = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
            'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
            'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
            'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
            'Y': '-.--', 'Z': '--..',
            '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
            '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.'
        }
        self.reverse_map = self.morse_map.copy() 
        self.build_tree()

    def insert(self, char, code):
        node = self.root
        for symbol in code:
            if symbol == '.':
                if node.left is None:
                    node.left = State("Dot")
                node = node.left
            elif symbol == '-':
                if node.right is None:
                    node.right = State("Dash")
                node = node.right
        node.val = char

    def build_tree(self):
        for char, code in self.morse_map.items():
            self.insert(char, code)

    def decode_char(self, morse_char):
        node = self.root
        log_lines = []
        log_lines.append(f"[Visual Tracker] Processing: {morse_char}")
        log_lines.append(f"  > Start at Root")
        
        for symbol in morse_char:
            if symbol == '.':
                if node.left:
                    log_lines.append("  > Input '.' -> Moved Left")
                    node = node.left
                else:
                    log_lines.append("  > Input '.' -> Dead End (Error)")
                    return "?", "\n".join(log_lines)
            elif symbol == '-':
                if node.right:
                    log_lines.append("  > Input '-' -> Moved Right")
                    node = node.right
                else:
                    log_lines.append("  > Input '-' -> Dead End (Error)")
                    return "?", "\n".join(log_lines)
        
        if node.val:
            log_lines.append(f"  > Arrived at Valid State: '{node.val}'")
            return node.val, "\n".join(log_lines)
        else:
            log_lines.append("  > Arrived at Intermediate State (No Letter Here)")
            return "?", "\n".join(log_lines)

    def encode_text(self, text):
        morse_output = []
        for char in text.upper():
            if char in self.reverse_map:
                morse_output.append(self.reverse_map[char]) 
            elif char == ' ':
                morse_output.append('/') 
            else:
                morse_output.append('?') 
        return " ".join(morse_output)