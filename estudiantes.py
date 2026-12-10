
# ==========================================
# SISTEMA DE REGISTRO DE ESTUDIANTES
# Programacion Orientada a Objetos (POO)
# ==========================================

# Definicion de la clase
class Estudiante:

    # Constructor de la clase
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    # Metodo para presentar al estudiante
    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}.")
        print(f"Tengo {self.edad} años.")
        print(f"Estudio la carrera de {self.carrera}.")

    # Metodo para indicar que el estudiante esta estudiando
    def estudiar(self):
        print(f"{self.nombre} esta estudiando actualmente.")


# Creacion de los objetos
estudiante1 = Estudiante("Carlos", 20, "Tecnologia de la Informatica")
estudiante2 = Estudiante("Maria", 19, "Administracion de Empresas")


# Mostrar informacion de los estudiantes
print("===================================")
print("   SISTEMA DE REGISTRO DE ESTUDIANTES")
print("===================================")

print("\n--- DATOS DEL ESTUDIANTE 1 ---")
estudiante1.presentarse()
estudiante1.estudiar()

print("\n--- DATOS DEL ESTUDIANTE 2 ---")
estudiante2.presentarse()
estudiante2.estudiar()

print("\n===================================")
print("   REGISTRO FINALIZADO")
print("===================================")
