from conexionBD import cursor, conexion

class Grupos:
    def __init__(self, gradogrupo, modalidad, carrera):
        self._gradogrupo = gradogrupo
        self._modalidad = modalidad
        self._carrera = carrera

    @property
    def gradogrupo(self):
        return self._gradogrupo

    @gradogrupo.setter
    def gradogrupo(self, value):
        self._gradogrupo = value

    @property
    def modalidad(self):
        return self._modalidad

    @modalidad.setter
    def modalidad(self, value):
        self._modalidad = value

    @property
    def carrera(self):
        return self._carrera

    @carrera.setter
    def carrera(self, value):
        self._carrera = value

    def insertar(self):
        try:
            cursor.execute("INSERT INTO grupos VALUES (NULL, %s, %s, %s)", (self.gradogrupo, self.modalidad, self.carrera))
            conexion.commit()
            return True
        except:
            return False
        
    @staticmethod
    def consultar():
        try:
            cursor.execute("select * from grupos")
            return cursor.fetchall()
        except:
            return []