"""
Patrón Decorator: Agregar efectos a acordes musicales
"""
from abc import ABC, abstractmethod
from patterns.factory_pattern import Chord

# Component Interface
class ChordEffect(ABC):
    @abstractmethod
    def get_notes(self):
        pass
    
    @abstractmethod
    def get_description(self):
        pass

# Concrete Component
class BasicChord(ChordEffect):
    def __init__(self, chord: Chord):
        self._chord = chord
    
    def get_notes(self):
        return self._chord.get_notes()
    
    def get_description(self):
        return self._chord.get_emotion()

# Base Decorator
class ChordDecorator(ChordEffect):
    def __init__(self, chord: ChordEffect):
        self._chord = chord
    
    def get_notes(self):
        return self._chord.get_notes()
    
    def get_description(self):
        return self._chord.get_description()

# Concrete Decorators
class ReverbDecorator(ChordDecorator):
    def get_notes(self):
        base_notes = self._chord.get_notes()
        # Simular reverb agregando notas eco
        return base_notes + [note + 12 for note in base_notes]  # Octava arriba
    
    def get_description(self):
        return self._chord.get_description() + " with reverb"

class DelayDecorator(ChordDecorator):
    def get_notes(self):
        base_notes = self._chord.get_notes()
        # Simular delay repitiendo notas
        return base_notes * 2  # Notas repetidas
    
    def get_description(self):
        return self._chord.get_description() + " with delay"

class DistortionDecorator(ChordDecorator):
    def get_notes(self):
        base_notes = self._chord.get_notes()
        # Simular distortion con notas más agresivas
        return [note + 7 for note in base_notes]  # Quinta aumentada
    
    def get_description(self):
        return self._chord.get_description() + " with distortion"