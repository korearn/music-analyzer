"""
Patrón Factory: Creación de acordes musicales
"""
from abc import ABC, abstractmethod
# Map MIDI note numbers to note names (C=0..B=11 modulo 12)
NOTE_NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
# Producto abstracto
class Chord(ABC):
    @abstractmethod
    def get_notes(self):
        pass

    @abstractmethod
    def get_name(self):
        pass

# Productos concretos
class MajorChord(Chord):
    def __init__(self, root):
        self.root = root
        self.notes = [root, root + 4, root + 7]  # Tónica, tercera mayor, quinta justa

    def get_notes(self):
        return self.notes

    def get_emotion(self):
        return "happy"
    
    def get_name(self):
        note_name = NOTE_NAMES[self.root % 12]
        return f"{note_name} Major"

class MinorChord(Chord):
    def __init__(self, root):
        self.root = root
        self.notes = [root, root + 3, root + 7]  # Tónica, tercera menor, quinta justar"

    def get_notes(self):
        return self.notes

    def get_emotion(self):
        return "sad"
    
    def get_name(self):
        note_name = NOTE_NAMES[self.root % 12]
        return f"{note_name} Minor"
    
class SeventhChord(Chord):
    def __init__(self, root):
        self.root = root
        self.notes = [root, root + 4, root + 7, root + 10]  # Tónica, tercera mayor, quinta justa, séptima menor

    def get_notes(self):
        return self.notes

    def get_emotion(self):
        return "jazzy"
    
    def get_name(self):
        note_name = NOTE_NAMES[self.root % 12]
        return f"{note_name}7"
    
# Factory
class ChordFactory:
    def create_chord(self, chord_symbol):
        root_note = 60 # C4 como ejemplo (MIDI 60)

        if 'm' in chord_symbol:
            return MinorChord(root_note)
        elif '7' in chord_symbol:
            return SeventhChord(root_note)
        else:
            return MajorChord(root_note)
        
# Uso del factory
factory = ChordFactory()
c_major = factory.create_chord('C')
a_minor = factory.create_chord('Am')
g_seventh = factory.create_chord('G7')

print(f"C Major notes: {c_major.get_notes()} - {c_major.get_emotion()}")
print(f"A Minor notes: {a_minor.get_notes()} - {a_minor.get_emotion()}")
print(f"G7 notes: {g_seventh.get_notes()} - {g_seventh.get_emotion()}")