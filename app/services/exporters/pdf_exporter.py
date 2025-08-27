from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from flask import Response
from .base_exporter import Exporter

class PdfExporter(Exporter):
    def export(self, data):
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=letter)
        
        y = 750
        for key, value in data.items():
            c.drawString(100, y, f"{key}: {value}")
            y -= 20
        
        c.showPage()
        c.save()
        buffer.seek(0)
        
        return Response(
            buffer,
            mimetype='application/pdf',
            headers={"Content-Disposition": "inline; filename=ficha_alumno.pdf"}
        )
