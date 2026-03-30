# =============================================================================
# ORQUESTADOR: main.py
# Responsabilidad: Punto de entrada de la aplicación.
# Su único trabajo es crear las dependencias y conectar las capas.
# NO debe contener lógica de negocio ni código de UI directamente.
# =============================================================================

import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTkinter


def main():
    """
    Función principal: inicializa las capas y arranca el loop de eventos de Tkinter.
    
    Flujo de inyección de dependencias:
      1. Se crea el servicio (lógica de negocio) — sin conocer nada de la UI.
      2. Se crea la ventana raíz de Tkinter.
      3. Se construye la UI, recibiendo el servicio como parámetro.
      4. Se inicia el loop principal (mainloop) que mantiene la ventana abierta.
    """
    # --- Paso 1: Instanciar la capa de servicios ---
    servicio = TareaServicio()

    # --- Paso 2: Crear la ventana raíz de Tkinter ---
    root = tk.Tk()

    # --- Paso 3: Construir la UI inyectando el servicio ---
    # La AppTkinter NO sabe cómo funciona TareaServicio internamente,
    # solo sabe que puede llamar a sus métodos públicos.
    _app = AppTkinter(root, servicio)

    # --- Paso 4: Iniciar el loop de eventos de Tkinter ---
    # mainloop() bloquea aquí y procesa todos los eventos (clics, teclas, etc.)
    # hasta que el usuario cierra la ventana.
    root.mainloop()


# Guard estándar de Python: solo ejecutar si este es el script principal.
# Esto permite que otros módulos importen de main.py sin ejecutar la app.
if __name__ == "__main__":
    main()
