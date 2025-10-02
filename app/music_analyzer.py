from patterns.strategy_pattern import MusicAnalyzer, BasicAnalysisStrategy, JazzAnalysisStrategy, RockAnalysisStrategy
from patterns.factory_pattern import ChordFactory

class AdvancedMusicAnalyzer:
    def __init__(self):
        self.analyzer = MusicAnalyzer()
        self.chord_factory = ChordFactory()

    def full_analysis(self, chord_progression):
        # Usar Factory para crear objetos chord
        chords = [self.chord_factory.create_chord(chord) for chord in chord_progression]

        # Usar Strategy para análisis
        analyses = {}

        self.analyzer.set_strategy(BasicAnalysisStrategy())
        analyses['basic'] = self.analyzer.analyze_progression(chord_progression)

        self.analyzer.set_strategy(JazzAnalysisStrategy())
        analyses['jazz'] = self.analyzer.analyze_progression(chord_progression)

        self.analyzer.set_strategy(RockAnalysisStrategy())
        analyses['rock'] = self.analyzer.analyze_progression(chord_progression)

        return {
            'chords': [{'symbol': prog, 'notes': chord.get_notes(), 'emotion': chord.get_emotion()} for prog, chord in zip(chord_progression, chords)],
            'analyses': analyses
        }