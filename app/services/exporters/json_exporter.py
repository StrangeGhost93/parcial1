from flask import jsonify
from .base_exporter import Exporter

class JsonExporter(Exporter):
    def export(self, data):
        return jsonify(data)
