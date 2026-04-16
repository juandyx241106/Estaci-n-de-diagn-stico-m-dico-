from xdxdxd import * # Asegúrate de que este archivo exista o comenta esta línea
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os # Útil para verificar rutas de archivos

class InterfazPrincipal:
    def __init__(self, ventana_principal):
        # 1. Definición Consistente de la Ventana
        self.ventana = ventana_principal
        self.ventana.title("Estación de Diagnóstico Médica")
        self.ventana.geometry("800x600") # Un poco más grande para mejor espacio
        self.ventana.configure(bg="#ecf0f1") # Fondo de ventana gris muy claro
        
        # Guardar referencias de imágenes para evitar que desaparezcan
        self.img_referencia = None

        # Configurar estilos (ttk)
        self.configurar_estilos()
        
        # 2. Crear las secciones principales (Jerarquía Correcta)
        self.crear_barra_superior()
        self.crear_contenido_principal()
        
    def configurar_estilos(self):
        """Configura los estilos de la aplicación"""
        self.estilo = ttk.Style()
        self.estilo.theme_use('clam') # Un tema más moderno que el predeterminado
    
    def crear_barra_superior(self):
        """Crea la barra superior con el logo y el título alineados a la izquierda"""
        color_barra = "#2c3e50" # Azul oscuro profesional
        
        # Frame contenedor de la barra superior
        self.frame_superior = tk.Frame(self.ventana, bg=color_barra, height=90)
        self.frame_superior.pack(side=tk.TOP, fill=tk.X)
        self.frame_superior.pack_propagate(False) # Mantiene la altura fija

        # --- SECCIÓN DEL LOGO/IMAGEN (Izquierda Superior) ---
        # Definimos el contenedor para la imagen ANTES que el título
        self.label_logo = tk.Label(self.frame_superior, bg=color_barra)
        
        # Empaquetamos el Label a la IZQUIERDA del frame superior
        # padx=(20, 10) añade espacio: 20px a la izquierda, 10px a la derecha
        self.label_logo.pack(side=tk.LEFT, padx=(20, 10), pady=10)

        # Intento de carga dinámica con Pillow
        nombre_archivo_imagen = "paciente_default.png" # Asegúrate de que este archivo exista
        
        if os.path.exists(nombre_archivo_imagen):
            try:
                # 1. Cargar imagen PIL
                img_pil = Image.open(nombre_archivo_imagen)
                
                # 2. Redimensionar (ajusta el tamaño según tu barra superior)
                # Un tamaño de 70x70 funciona bien para una barra de 90px de alto
                img_redimensionada = img_pil.resize((70, 70))
                
                # 3. Convertir a PhotoImage
                self.img_referencia = ImageTk.PhotoImage(img_redimensionada)
                
                # 4. Asignar la imagen al Label
                self.label_logo.config(image=self.img_referencia)
                
                # 5. ELIMINAR EL FONDO GRIS:
                # Al configurar bg=color_barra arriba, el fondo del Label 
                # coincide perfectamente con el de la barra superior.
                
            except Exception as e:
                print(f"Error al procesar la imagen con Pillow: {e}")
                self.mostrar_placeholder_logo()
        else:
            print(f"Aviso: No se encontró el archivo de imagen '{nombre_archivo_imagen}'.")
            self.mostrar_placeholder_logo()

        # --- SECCIÓN DEL TÍTULO (A la derecha del Logo) ---
        titulo = tk.Label(
            self.frame_superior,
            text="Nombre de Usuario",
            font=("Segoe UI", 19, "bold"), # Fuente más moderna
            bg=color_barra,
            fg="white"
        )
        # Empaquetamos el título también a la IZQUIERDA. 
        # Al estar después del logo en el código, aparecerá a su derecha.
        titulo.pack(side=tk.LEFT, pady=15)

    def mostrar_placeholder_logo(self):
        """Muestra un texto simple si la imagen falla, sin recuadro gris feo"""
        self.label_logo.config(
            text="[LOGO]", 
            fg="white", 
            font=("Arial", 10, "bold"),
            bg="#2c3e50" # Mismo color de la barra
        )
    
    def crear_contenido_principal(self):
        """Crea el área de contenido principal blanca y limpia"""
        # Frame blanco contenedor
        self.frame_contenido = tk.Frame(self.ventana, bg="white", bd=1, relief=tk.SOLID)
        self.frame_contenido.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Panel izquierdo fijo con área de texto y scroll
        frame_panel_izquierdo = tk.Frame(self.frame_contenido, bg="white", width=240, height=240)
        frame_panel_izquierdo.pack(side=tk.LEFT, padx=(20, 10), pady=20)
        frame_panel_izquierdo.pack_propagate(False)
        
        etiqueta_panel = tk.Label(
            frame_panel_izquierdo,
            text="Registro de eventos",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#34495e"
        )
        etiqueta_panel.pack(anchor=tk.W, pady=(0, 10), padx=10)
        
        # Contenedor para el Text y la scrollbar
        frame_text = tk.Frame(frame_panel_izquierdo, bg="white")
        frame_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.text_area = tk.Text(
            frame_text,
            wrap=tk.WORD,
            font=("Segoe UI", 11),
            bg="#f7f9fb",
            fg="#2c3e50",
            bd=1,
            relief=tk.SOLID,
            padx=10,
            pady=10,
            state=tk.DISABLED
        )
        self.text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar_texto = tk.Scrollbar(frame_text, command=self.text_area.yview)
        scrollbar_texto.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_area.configure(yscrollcommand=scrollbar_texto.set)
        
        # Texto de ejemplo que se puede actualizar con un método.
        self.actualizar_texto("Bienvenido a la estación de diagnóstico médico.\n\nAquí aparecerán los eventos importantes, las instrucciones y los mensajes de estado.")

    def actualizar_texto(self, texto):
        """Actualiza el contenido del área de texto no editable"""
        self.text_area.configure(state=tk.NORMAL)
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, texto)
        self.text_area.configure(state=tk.DISABLED)
    
    def accion_boton(self):
        """Acción del botón de ejemplo"""
        messagebox.showinfo("Sistema Médico", "¡Función de registro activada!")


def main():
    # Crear la ventana raíz de Tkinter
    root = tk.Tk()
    
    # Intentar cargar un icono para la ventana (opcional)
    # if os.path.exists("icono.ico"): root.iconbitmap("icono.ico")
    
    # Instanciar la aplicación
    app = InterfazPrincipal(root)
    
    # Iniciar el bucle principal de eventos
    root.mainloop()


if __name__ == "__main__":
    main()