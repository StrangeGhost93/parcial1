from flask import Blueprint
from app.services.alumno_service import AlumnoService
from app.services.exporters.json_exporter import JsonExporter
from app.services.exporters.pdf_exporter import PdfExporter

alumno_bp = Blueprint('alumno', __name__)

@alumno_bp.route('/alumno/<int:legajo>/json', methods=['GET'])
def ficha_alumno_json(legajo):
    data = AlumnoService.get_ficha_alumno(legajo)
    if not data:
        return {"error": "Alumno no encontrado"}, 404
    return JsonExporter().export(data)

@alumno_bp.route('/alumno/<int:legajo>/pdf', methods=['GET'])
def ficha_alumno_pdf(legajo):
    data = AlumnoService.get_ficha_alumno(legajo)
    if not data:
        return {"error": "Alumno no encontrado"}, 404
    return PdfExporter().export(data)
