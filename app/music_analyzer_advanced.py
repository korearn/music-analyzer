"""
Aplicación musical que integra todos los patrones de diseño
"""
from patterns.strategy_pattern import MusicAnalyzer, BasicAnalysisStrategy, JazzAnalysisStrategy, RockAnalysisStrategy
from patterns.factory_pattern import ChordFactory
from patterns.observer_pattern import ProgressionManager, ProgressionHistory, RealTimeVisualizer, ChordRecommendationEngine
from patterns.decorator_pattern import BasicChord, ReverbDecorator, DelayDecorator

class AdvancedMusicApp:
    def __init__(self):
        self.analyzer = MusicAnalyzer()
        self.chord_factory = ChordFactory()
        self.progression_manager = ProgressionManager()
        
        # Configurar observadores
        self.history = ProgressionHistory()
        self.visualizer = RealTimeVisualizer()
        self.recommender = ChordRecommendationEngine()
        
        self.progression_manager.add_observer(self.history)
        self.progression_manager.add_observer(self.visualizer)
        self.progression_manager.add_observer(self.recommender)
    
    def analyze_with_strategies(self, progression):
        """Analiza una progresión con todas las estrategias"""
        analyses = {}
        
        # Strategy Pattern
        self.analyzer.set_strategy(BasicAnalysisStrategy())
        analyses['basic'] = self.analyzer.analyze_progression(progression)
        
        self.analyzer.set_strategy(JazzAnalysisStrategy())
        analyses['jazz'] = self.analyzer.analyze_progression(progression)
        
        self.analyzer.set_strategy(RockAnalysisStrategy())
        analyses['rock'] = self.analyzer.analyze_progression(progression)
        
        # Factory Pattern
        chords = []
        for chord_symbol in progression:
            chord = self.chord_factory.create_chord(chord_symbol)
            
            # Decorator Pattern - Aplicar efectos
            decorated_chord = DelayDecorator(ReverbDecorator(BasicChord(chord)))
            
            chords.append({
                'symbol': chord_symbol,
                'base_notes': chord.get_notes(),
                'decorated_notes': decorated_chord.get_notes(),
                'description': decorated_chord.get_description()
            })
        
        # Observer Pattern - Notificar del cambio
        self.progression_manager.set_progression(progression, analyses['basic'])
        
        return {
            'progression': progression,
            'chords': chords,
            'analyses': analyses,
            'history_count': len(self.history.history),
            'recommendations': self.recommender.recommendations
        }

# Prueba de la aplicación completa
if __name__ == '__main__':
    app = AdvancedMusicApp()
    
    print("🎵 APLICACIÓN MUSICAL COMPLETA")
    print("=" * 50)
    
    test_progression = ['C', 'G7', 'Am', 'F']
    result = app.analyze_with_strategies(test_progression)
    
    print(f"Progresión: {result['progression']}")
    print(f"Entradas en historial: {result['history_count']}")
    print(f"Recomendaciones: {result['recommendations']}")
    
    print("\nAcordes con efectos:")
    for chord in result['chords']:
        print(f"  {chord['symbol']}: {chord['description']}")
    
    print("\nAnálisis:")
    for style, analysis in result['analyses'].items():
        print(f"  {style}: {analysis}")