# tests/test_patterns.py - VERSIÓN CORREGIDA
import unittest
import sys
import os

# Agregar el directorio app al path de Python
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'app'))

from patterns.strategy_pattern import BasicAnalysisStrategy, JazzAnalysisStrategy, RockAnalysisStrategy, MusicAnalyzer
from patterns.factory_pattern import ChordFactory

class TestStrategyPattern(unittest.TestCase):
    
    def test_basic_analysis(self):
        """Prueba el análisis básico de progresiones"""
        strategy = BasicAnalysisStrategy()
        result = strategy.analyze(['C', 'G', 'Am', 'F'])
        
        self.assertEqual(result['type'], 'basic')
        self.assertEqual(result['chord_count'], 4)
        self.assertEqual(len(result['unique_chords']), 4)
        self.assertIn(result['complexity'], ['simple', 'complex'])
    
    def test_jazz_analysis(self):
        """Prueba el análisis de progresiones jazz"""
        strategy = JazzAnalysisStrategy()
        result = strategy.analyze(['Cmaj7', 'Dm7', 'G7', 'Cmaj7'])
        
        self.assertEqual(result['type'], 'jazz')
        self.assertEqual(result['jazz_chord_count'], 4)
        self.assertEqual(result['jazz_ratio'], 1.0)
        self.assertEqual(result['analysis'], 'Jazz progression')
    
    def test_rock_analysis(self):
        """Prueba el análisis de progresiones rock"""
        strategy = RockAnalysisStrategy()
        result = strategy.analyze(['C5', 'G5', 'F5', 'C5'])
        
        self.assertEqual(result['type'], 'rock')
        self.assertEqual(result['power_chord_count'], 4)
        self.assertEqual(result['energy_level'], 'high')
    
    def test_music_analyzer_context(self):
        """Prueba el contexto que usa las estrategias"""
        analyzer = MusicAnalyzer()
        
        # Probar con estrategia básica
        analyzer.set_strategy(BasicAnalysisStrategy())
        result = analyzer.analyze_progression(['C', 'G'])
        self.assertEqual(result['chord_count'], 2)
        
        # Cambiar a estrategia jazz
        analyzer.set_strategy(JazzAnalysisStrategy())
        result = analyzer.analyze_progression(['Cmaj7'])
        self.assertEqual(result['jazz_chord_count'], 1)

class TestFactoryPattern(unittest.TestCase):
    
    def test_major_chord_creation(self):
        """Prueba la creación de acordes mayores"""
        factory = ChordFactory()
        chord = factory.create_chord('C')
        
        self.assertEqual(chord.get_emotion(), 'happy')
        # Verificar que devuelve una lista de notas
        self.assertIsInstance(chord.get_notes(), list)
    
    def test_minor_chord_creation(self):
        """Prueba la creación de acordes menores"""
        factory = ChordFactory()
        chord = factory.create_chord('Am')
        
        self.assertEqual(chord.get_emotion(), 'sad')
        self.assertIsInstance(chord.get_notes(), list)
    
    def test_seventh_chord_creation(self):
        """Prueba la creación de acordes de séptima"""
        factory = ChordFactory()
        chord = factory.create_chord('G7')
        
        self.assertEqual(chord.get_emotion(), 'jazzy')
        self.assertIsInstance(chord.get_notes(), list)

if __name__ == '__main__':
    # Ejecutar las pruebas
    unittest.main(verbosity=2)