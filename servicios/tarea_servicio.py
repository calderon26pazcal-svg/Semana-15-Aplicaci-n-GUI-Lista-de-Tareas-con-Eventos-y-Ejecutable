# =============================================================================
# CAPA DE SERVICIOS: servicios/tarea_servicio.py
# Responsabilidad: Contiene TODA la lógica de negocio.
# Esta capa NO sabe nada de Tkinter ni de la interfaz gráfica.
# Recibe datos, los procesa y devuelve resultados a la capa UI.
# =============================================================================

from modelos.tarea import Tarea


class TareaServicio:
    """
    Servicio que gestiona el ciclo de vida de las tareas.
    Actúa como intermediario entre la UI y el modelo de datos.
    
    Decisión de diseño: usamos una lista en memoria como almacenamiento.
    En un sistema real, esta capa se conectaría a una base de datos
    sin que la UI necesite cambiar.
    """

    def __init__(self):
        """Inicializa el repositorio en memoria de tareas."""
        # Lista privada que actúa como "base de datos" en memoria
        self._tareas: list[Tarea] = []

    # ------------------------------------------------------------------
    # OPERACIÓN: Agregar
    # ------------------------------------------------------------------
    def agregar_tarea(self, descripcion: str) -> Tarea:
        """
        Crea y registra una nueva tarea.
        
        Args:
            descripcion (str): Texto de la nueva tarea.
            
        Returns:
            Tarea: El objeto Tarea recién creado.
            
        Raises:
            ValueError: Si la descripción está vacía o solo tiene espacios.
        """
        # Regla de negocio: no permitir tareas sin descripción
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía.")
        
        nueva_tarea = Tarea(descripcion)
        self._tareas.append(nueva_tarea)
        return nueva_tarea

    # ------------------------------------------------------------------
    # OPERACIÓN: Marcar como completada
    # ------------------------------------------------------------------
    def completar_tarea(self, tarea_id: int) -> Tarea | None:
        """
        Marca una tarea existente como completada por su ID.
        
        Args:
            tarea_id (int): ID único de la tarea a completar.
            
        Returns:
            Tarea | None: La tarea actualizada, o None si no se encontró.
        """
        tarea = self._buscar_por_id(tarea_id)
        if tarea and not tarea.estado_completado:
            tarea.marcar_completada()
        return tarea  # Devolvemos la tarea para que la UI actualice el feedback visual

    # ------------------------------------------------------------------
    # OPERACIÓN: Eliminar
    # ------------------------------------------------------------------
    def eliminar_tarea(self, tarea_id: int) -> bool:
        """
        Elimina permanentemente una tarea por su ID.
        
        Args:
            tarea_id (int): ID único de la tarea a eliminar.
            
        Returns:
            bool: True si se eliminó correctamente, False si no existía.
        """
        tarea = self._buscar_por_id(tarea_id)
        if tarea:
            self._tareas.remove(tarea)
            return True
        return False

    # ------------------------------------------------------------------
    # OPERACIÓN: Listar
    # ------------------------------------------------------------------
    def listar_tareas(self) -> list[Tarea]:
        """
        Devuelve una copia de la lista de todas las tareas.
        
        Returns:
            list[Tarea]: Lista con todas las tareas registradas.
        """
        # Devolvemos una copia para evitar que la UI modifique el estado interno
        return list(self._tareas)

    # ------------------------------------------------------------------
    # MÉTODO PRIVADO: Búsqueda interna por ID
    # ------------------------------------------------------------------
    def _buscar_por_id(self, tarea_id: int) -> Tarea | None:
        """
        Método de uso interno: busca una tarea por su ID único.
        
        Args:
            tarea_id (int): El ID a buscar.
            
        Returns:
            Tarea | None: La tarea encontrada o None.
        """
        for tarea in self._tareas:
            if tarea.id == tarea_id:
                return tarea
        return None
