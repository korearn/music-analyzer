"""
Patrón Observer: Notificaciones cuando cambia una progresión musical
"""
from abc import ABC, abstractmethod
from typing import List

# Observer Interface
class ProgressionObserver(ABC):
    @abstractmethod
    def update(self, progression: List[str], analysis: dict):
        pass

# Subject (Observable)
class ProgressionManager:
    def __init__(self):
        self._observers: List[ProgressionObserver] = []
        self._current_progression = []
        self._analysis = {}
    
    def add_observer(self, observer: ProgressionObserver):
        self._observers.append(observer)
    
    def remove_observer(self, observer: ProgressionObserver):
        self._observers.remove(observer)
    
    def notify_observers(self):
        for observer in self._observers:
            observer.update(self._current_progression, self._analysis)
    
    def set_progression(self, progression: List[str], analysis: dict = None):
        self._current_progression = progression
        self._analysis = analysis or {}
        self.notify_observers()
    
    def add_chord(self, chord: str, analysis: dict = None):
        self._current_progression.append(chord)
        self._analysis = analysis or {}
        self.notify_observers()

# Concrete Observers
class ProgressionHistory(ProgressionObserver):
    def __init__(self):
        self.history = []
    
    def update(self, progression, analysis):
        history_entry = {
            'progression': progression.copy(),
            'analysis': analysis.copy(),
            'timestamp': '2024-01-18 12:00:00'  # En app real usar datetime.now()
        }
        self.history.append(history_entry)
        print(f"📝 Historial: Guardada progresión {progression}")

class RealTimeVisualizer(ProgressionObserver):
    def update(self, progression, analysis):
        print(f"🎨 Visualizador: Mostrando {progression} con análisis {analysis.get('type', 'unknown')}")

class ChordRecommendationEngine(ProgressionObserver):
    def __init__(self):
        self.recommendations = []
    
    def update(self, progression, analysis):
        if progression:
            last_chord = progression[-1]
            # Recomendaciones simples basadas en el último acorde
            if 'm' in last_chord:
                self.recommendations = ['F', 'C', 'G', 'Dm']
            elif '7' in last_chord:
                self.recommendations = ['Cmaj7', 'Am7', 'Dm7', 'G7']
            else:
                self.recommendations = ['G', 'Am', 'F', 'C']
            
            print(f"💡 Recomendaciones: {self.recommendations} basadas en {last_chord}")