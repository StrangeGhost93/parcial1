from app.models.alumno import Alumno
from app.models.facultad import Facultad

class AlumnoService:
    @staticmethod
    def get_ficha_alumno(legajo):
        alumno = Alumno.query.filter_by(legajo=legajo).first()
        if not alumno:
            return None
        
        facultad = Facultad.query.get(alumno.facultad_id)
        
        return {
            "Legajo": alumno.legajo,
            "Apellido": alumno.apellido,
            "Nombre": alumno.nombre,
            "Facultad": facultad.nombre if facultad else "No registrada"
        }
