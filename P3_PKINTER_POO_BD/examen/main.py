from grupos import grupos
from tkinter import *
from tkinter import messagebox

class App:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Gestion de Grupos")
        self.ventana.geometry("800x800")
        self.ventana.resizable(0,0)
        self.main()
# ----------- Vistas de coches -----------------------------------------------
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()     

    def main(self):
        self.borrarPantalla()
        Label(self.ventana, text="\n...:: MENU GRUPOS ::...").pack(pady=10)
        Button(self.ventana, text="1.- Agregar", command=self.insertar_view).pack(pady=10)
        Button(self.ventana, text="2.- Mostrar", command=self.consultar_view).pack(pady=10)
        Button(self.ventana, text="3.- Regresar", command=self.main).pack(pady=10)

    def insertar_view(self):
        self.borrarPantalla()
        Label(self.ventana, text="...Ingresar los datos del grupos...").pack(pady=10)

        Label(self.ventana, text="Grado y Grupo: ", anchor= 'e').pack(pady=10)
        self.gradogrupo = Entry(self.ventana)
        self.gradogrupo.focus()
        self.gradogrupo.pack(pady=5)

        Label(self.ventana, text="Modalidad: ").pack(pady=10)
        self.modalidad = Entry(self.ventana)
        self.modalidad.pack(pady=5)

        Label(self.ventana, text="Carrera: ").pack(pady=10)
        self.carrera = Entry(self.ventana)
        self.carrera.pack(pady=5)
        Button(self.ventana, text="Guardar", command=lambda: {self.insertar_controller(), self.insertar_view()}).pack(pady=5)
        Button(self.ventana, text= "Regresar", command=self.main).pack(pady=5)

    def consultar_view(self):
        self.borrarPantalla()
        Label(self.ventana, text="...::Consultar Grupos::...").pack(pady=10)
        filas=""
        filas=self.consultar_controller(filas)
        Label(self.ventana, text=f"{'Registro #':<15}{'ID':<15}{'Grado y Grupo':<15}{'Modalidad':<15}{'Carrera':<15}").pack(pady=10)
        Label(self.ventana, text=f"{filas}").pack(pady=10)
        Button(self.ventana, text="Regresar", command=self.main).pack(pady=5)

    #--------------- Controladores -------------------------------------------

    def respuesta_sql(self, respuesta):
            if respuesta:
                messagebox.showinfo(title="... Exitoso ...", message= "¡Accion Realizada con Exito!")
            else:
                messagebox.showerror(title="... ¡ Verifica por favor ! ...", message="¡Opcion invalida! Oprima cualquier tecla para continuar...")
    
    def insertar_controller(self):
        grupo = grupos.Grupos(self.gradogrupo.get(), self.modalidad.get(), self.carrera.get())                    
        respuesta = grupo.insertar()
        self.respuesta_sql(respuesta)
        del grupo
        # self.insertar_view()

    def consultar_controller(self, filas):
        registros=grupos.Grupos.consultar()
        print(registros)
        if len(registros) > 0:
            numero_grupos=1
            for fila in registros:
                #Se va a concatenar con el + 
                filas=filas + f"{numero_grupos:<15}{fila[0]:<15}{fila[1]:<15}{fila[2]:<15}{fila[3]:<15}\n"
                numero_grupos += 1
        else:
            filas = "... ¡No existe datos que mostrar por el momento! ..."
        return filas



if __name__=="__main__":
    ventana = Tk()
    app = App(ventana)
    ventana.mainloop()

    #Paquete vistas
    #paquete controlador

