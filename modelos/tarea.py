# =============================================================================
# CAPA DE MODELO: modelos/tarea.py
# Responsabilidad: Define la estructura de datos de una Tarea.
# No contiene lógica de negocio ni código de interfaz gráfica.
# =============================================================================

class Tarea:
    """
    Representa una tarea individual dentro de la lista de tareas.
    
    Atributos:
        id (int): Identificador único autoincremental de la tarea.
        descripcion (str): Texto descriptivo de la tarea ingresado por el usuario.
        estado_completado (bool): Indica si la tarea ha sido marcada como completada.
    """

    # Contador de clase para generar IDs únicos sin depender de una BD
    _contador_id = 0

    def __init__(self, descripcion: str):
        """
        Inicializa una nueva tarea con descripción dada y estado pendiente.
        
        Args:
            descripcion (str): El texto de la tarea a realizar.
        """
        # Incrementamos el contador de clase y asignamos el ID a esta instancia
        Tarea._contador_id += 1
        self.id: int = Tarea._contador_id
        self.descripcion: str = descripcion.strip()
        self.estado_completado: bool = False  # Por defecto, toda tarea nace como pendiente

    def marcar_completada(self):
        """Cambia el estado de la tarea a completada (toggle on)."""
        self.estado_completado = True

    def __repr__(self) -> str:
        """Representación de cadena útil para depuración."""
        estado = "✓ Hecho" if self.estado_completado else "◻ Pendiente"
        return f"Tarea(id={self.id}, descripcion='{self.descripcion}', estado='{estado}')"
