import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'app'))

from patterns.decorator_pattern import BasicChord, ReverbDecorator, DelayDecorator, DistortionDecorator
from patterns.factory_pattern import ChordFactory

class TestDecoratorPattern(unittest.TestCase):
    
    def test_basic_chord(self):
        """Prueba el acorde básico sin decoradores"""
        factory = ChordFactory()
        chord = factory.create_chord('C')
        basic_chord = BasicChord(chord)
        
        self.assertEqual(basic_chord.get_description(), 'happy')
        self.assertEqual(len(basic_chord.get_notes()), 3)
    
    def test_reverb_decorator(self):
        """Prueba el decorador de reverb"""
        factory = ChordFactory()
        chord = factory.create_chord('C')
        reverb_chord = ReverbDecorator(BasicChord(chord))
        
        self.assertIn('with reverb', reverb_chord.get_description())
        self.assertEqual(len(reverb_chord.get_notes()), 6)  # 3 notas + 3 eco
    
    def test_multiple_decorators(self):
        """Prueba múltiples decoradores encadenados"""
        factory = ChordFactory()
        chord = factory.create_chord('Am')
        
        # Encadenar múltiples efectos
        decorated_chord = DistortionDecorator(
            DelayDecorator(
                ReverbDecorator(
                    BasicChord(chord)
                )
            )
        )
        
        description = decorated_chord.get_description()
        self.assertIn('sad', description)
        self.assertIn('with reverb', description)
        self.assertIn('with delay', description)
        self.assertIn('with distortion', description)
        
        notes = decorated_chord.get_notes()
        self.assertGreater(len(notes), 3)  # Debería tener más notas que el básico

if __name__ == '__main__':
    unittest.main()