"""
Patrón Stategy: Difetentes estrategias de análisis musical
"""
from abc import ABC, abstractmethod
# Interface común para todas las estrategias de análisis
class AnalysisStrategy(ABC):
    @abstractmethod
    def analyze(self, chords):
        pass

# Estrategia concreta: Análisis básico
class BasicAnalysisStrategy(AnalysisStrategy):
    def analyze(self, chords):
        return {
            'type': 'basic',
            'chord_count': len(chords),
            'unique_chords': list(set(chords)),
            'complexity': 'simple' if len(chords) <=4 else 'complex'
        }

# Estrategia concreta: Análisis jazz
class JazzAnalysisStrategy(AnalysisStrategy):
    def analyze(self, chords):
        jazz_chords = [c for c in chords if '7' in c or 'maj7' in c or 'm7' in c]
        return {
            'type': 'jazz',
            'jazz_chord_count': len(jazz_chords),
            'jazz_ratio': len(jazz_chords) / len(chords) if chords else 0,
            'analysis': 'Jazz progression' if len(jazz_chords) > 1 else 'Mixed progression'
        }
# Estrategia concreta: Análisis rock/pop
class RockAnalysisStrategy(AnalysisStrategy):
    def analyze(self, chords):
        power_chords = [c for c in chords if '5' in c or len(c) == 1] # C5, D5 o acordes simples
        return {
            'type': 'rock',
            'power_chord_count': len(power_chords),
            'energy_level': 'high' if len(power_chords) > 2 else 'medium'
        }

# Contexto que utiliza la estrategia
class MusicAnalyzer:
    def __init__(self, strategy: AnalysisStrategy = None):
        self._strategy = strategy or BasicAnalysisStrategy()

    def set_strategy(self, strategy: AnalysisStrategy):
        self._strategy = strategy

    def analyze_progression(self, chords):
        return self._strategy.analyze(chords)