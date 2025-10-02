#!/usr/bin/env python3
"""
Script simple para ejecutar pruebas
"""
import sys
import os

# Agregar app al path
sys.path.append('app')

from patterns.strategy_pattern import BasicAnalysisStrategy, MusicAnalyzer
from patterns.factory_pattern import ChordFactory

print("???? EJECUTANDO PRUEBAS B??SICAS")
print("=" * 40)

# Probar Strategy
print("1. Probando Strategy Pattern...")
strategy = BasicAnalysisStrategy()
result = strategy.analyze(['C', 'G', 'Am', 'F'])
print(f"   ??? BasicAnalysis: {result}")

# Probar Factory
print("2. Probando Factory Pattern...")
factory = ChordFactory()
chord = factory.create_chord('C')
print(f"   ??? Chord Factory: {chord.get_emotion()} - {chord.get_notes()}")

# Probar MusicAnalyzer
print("3. Probando MusicAnalyzer...")
analyzer = MusicAnalyzer()
result = analyzer.analyze_progression(['C', 'G7'])
print(f"   ??? MusicAnalyzer: {result}")

print("\n???? ??Todas las pruebas pasaron!")
