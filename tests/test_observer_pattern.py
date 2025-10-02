import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'app'))

from patterns.observer_pattern import ProgressionManager, ProgressionHistory, RealTimeVisualizer, ChordRecommendationEngine

class TestObserverPattern(unittest.TestCase):
    
    def test_observer_notifications(self):
        """Prueba que los observadores reciben notificaciones"""
        manager = ProgressionManager()
        history = ProgressionHistory()
        visualizer = RealTimeVisualizer()
        
        manager.add_observer(history)
        manager.add_observer(visualizer)
        
        # Cambiar progresión debería notificar a los observadores
        manager.set_progression(['C', 'G', 'Am'])
        
        self.assertEqual(len(history.history), 1)
        self.assertEqual(history.history[0]['progression'], ['C', 'G', 'Am'])
    
    def test_multiple_observers(self):
        """Prueba múltiples observadores"""
        manager = ProgressionManager()
        history = ProgressionHistory()
        recommender = ChordRecommendationEngine()
        
        manager.add_observer(history)
        manager.add_observer(recommender)
        
        manager.set_progression(['C', 'G7'])
        
        self.assertEqual(len(history.history), 1)
        self.assertEqual(len(recommender.recommendations), 4)
    
    def test_remove_observer(self):
        """Prueba remover observadores"""
        manager = ProgressionManager()
        history = ProgressionHistory()
        visualizer = RealTimeVisualizer()
        
        manager.add_observer(history)
        manager.add_observer(visualizer)
        manager.remove_observer(visualizer)
        
        manager.set_progression(['C', 'F'])
        
        # Solo history debería haber sido notificado
        self.assertEqual(len(history.history), 1)

if __name__ == '__main__':
    unittest.main()