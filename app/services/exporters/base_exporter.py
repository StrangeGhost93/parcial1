from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, data):
        """Método que debe implementar cada exportador"""
        pass
