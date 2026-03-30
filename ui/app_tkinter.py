# =============================================================================
# CAPA DE INTERFAZ GRÁFICA: ui/app_tkinter.py
# Responsabilidad: ÚNICAMENTE presentar datos y capturar eventos del usuario.
# Esta capa NO contiene lógica de negocio; delega todo al TareaServicio.
# =============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    """
    Clase principal de la interfaz gráfica.
    
    Patrón de diseño: esta clase actúa como Presenter/Controller en el patrón
    MVC/MVP. Captura eventos del usuario, los delega al servicio y actualiza
    la vista con los resultados devueltos.
    
    Decisión de arquitectura: la instancia de TareaServicio se recibe como
    parámetro (inyección de dependencia), lo que facilita pruebas unitarias
    y desacopla completamente la UI de la lógica.
    """

    # ---------------------------------------------------------------
    # Constantes de estilo visual — centralizadas para fácil ajuste
    # ---------------------------------------------------------------
    COLOR_FONDO          = "#1E1E2E"   # Fondo principal (morado oscuro)
    COLOR_PANEL          = "#2A2A3E"   # Paneles internos
    COLOR_ACENTO         = "#7C6AF7"   # Color de acento (violeta)
    COLOR_ACENTO_HOVER   = "#9B8FFF"   # Acento al pasar el ratón
    COLOR_TEXTO          = "#CDD6F4"   # Texto principal (claro)
    COLOR_TEXTO_GRIS     = "#585B70"   # Texto de tarea completada
    COLOR_COMPLETADA     = "#313244"   # Fondo de fila completada
    COLOR_PELIGRO        = "#F38BA8"   # Botón de eliminar (rojo suave)
    COLOR_EXITO          = "#A6E3A1"   # Color de éxito (verde suave)
    FUENTE_TITULO        = ("Segoe UI", 22, "bold")
    FUENTE_NORMAL        = ("Segoe UI", 11)
    FUENTE_BOTON         = ("Segoe UI", 10, "bold")
    FUENTE_ENTRY         = ("Segoe UI", 12)

    def __init__(self, root: tk.Tk, servicio: TareaServicio):
        """
        Inicializa la interfaz gráfica.
        
        Args:
            root (tk.Tk): La ventana raíz de Tkinter.
            servicio (TareaServicio): Instancia del servicio inyectado.
        """
        self.root = root
        self.servicio = servicio  # Inyección de dependencia

        self._configurar_ventana()
        self._construir_ui()
        self._registrar_eventos()  # Bindings de teclado y ratón

    # ---------------------------------------------------------------
    # CONFIGURACIÓN INICIAL DE LA VENTANA
    # ---------------------------------------------------------------
    def _configurar_ventana(self):
        """Configura las propiedades básicas de la ventana principal."""
        self.root.title("📋 Lista de Tareas")
        self.root.geometry("700x580")
        self.root.minsize(500, 400)
        self.root.configure(bg=self.COLOR_FONDO)
        # Centrar la ventana en la pantalla al iniciar
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (700 // 2)
        y = (self.root.winfo_screenheight() // 2) - (580 // 2)
        self.root.geometry(f"700x580+{x}+{y}")

    # ---------------------------------------------------------------
    # CONSTRUCCIÓN DE LA INTERFAZ (Widgets)
    # ---------------------------------------------------------------
    def _construir_ui(self):
        """Construye y organiza todos los widgets de la interfaz."""
        # --- Marco contenedor principal con padding ---
        marco_principal = tk.Frame(self.root, bg=self.COLOR_FONDO)
        marco_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # --- SECCIÓN 1: Encabezado / Título ---
        self._crear_encabezado(marco_principal)

        # --- SECCIÓN 2: Panel de entrada de nueva tarea ---
        self._crear_panel_entrada(marco_principal)

        # --- SECCIÓN 3: Lista de tareas (Treeview) ---
        self._crear_lista_tareas(marco_principal)

        # --- SECCIÓN 4: Barra de botones de acción ---
        self._crear_barra_botones(marco_principal)

        # --- SECCIÓN 5: Barra de estado inferior ---
        self._crear_barra_estado(marco_principal)

    def _crear_encabezado(self, padre):
        """Crea el título de la aplicación."""
        marco = tk.Frame(padre, bg=self.COLOR_FONDO)
        marco.pack(fill=tk.X, pady=(0, 15))

        tk.Label(
            marco,
            text="📋  Mi Lista de Tareas",
            font=self.FUENTE_TITULO,
            bg=self.COLOR_FONDO,
            fg=self.COLOR_ACENTO
        ).pack(side=tk.LEFT)

        # Etiqueta dinámica de contador (ej. "3 tareas")
        self.lbl_contador = tk.Label(
            marco,
            text="0 tareas",
            font=("Segoe UI", 10),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_GRIS
        )
        self.lbl_contador.pack(side=tk.RIGHT, padx=5)

    def _crear_panel_entrada(self, padre):
        """Crea el campo de texto para ingresar nuevas tareas."""
        marco = tk.Frame(padre, bg=self.COLOR_PANEL, bd=0)
        marco.pack(fill=tk.X, pady=(0, 12))
        marco.configure(highlightbackground=self.COLOR_ACENTO, highlightthickness=1)

        # Campo de texto (Entry) para la descripción
        self.entry_descripcion = tk.Entry(
            marco,
            font=self.FUENTE_ENTRY,
            bg=self.COLOR_PANEL,
            fg=self.COLOR_TEXTO,
            insertbackground=self.COLOR_ACENTO,  # Color del cursor de texto
            relief=tk.FLAT,
            bd=0
        )
        self.entry_descripcion.pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=12, pady=10
        )
        # Placeholder visual
        self._configurar_placeholder(self.entry_descripcion, "✏️  Escribe una nueva tarea...")

        # Botón "Añadir Tarea" junto al campo de texto
        self.btn_agregar = tk.Button(
            marco,
            text="+ Añadir",
            font=self.FUENTE_BOTON,
            bg=self.COLOR_ACENTO,
            fg="white",
            activebackground=self.COLOR_ACENTO_HOVER,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            pady=8,
            command=self._accion_agregar_tarea  # Evento de clic
        )
        self.btn_agregar.pack(side=tk.RIGHT, padx=8, pady=6)

    def _crear_lista_tareas(self, padre):
        """
        Crea el componente Treeview para mostrar las tareas.
        Se usa Treeview (en lugar de Listbox) porque permite columnas,
        íconos y estilos de fila individuales (tareas completadas en gris).
        """
        marco = tk.Frame(padre, bg=self.COLOR_PANEL)
        marco.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Configuración de estilos del Treeview
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "TareaTree.Treeview",
            background=self.COLOR_PANEL,
            foreground=self.COLOR_TEXTO,
            rowheight=38,
            fieldbackground=self.COLOR_PANEL,
            borderwidth=0,
            font=("Segoe UI", 11)
        )
        estilo.configure(
            "TareaTree.Treeview.Heading",
            background=self.COLOR_FONDO,
            foreground=self.COLOR_ACENTO,
            relief=tk.FLAT,
            font=("Segoe UI", 10, "bold")
        )
        estilo.map(
            "TareaTree.Treeview",
            background=[("selected", self.COLOR_ACENTO)],
            foreground=[("selected", "white")]
        )

        # Creación del Treeview con columnas definidas
        self.treeview = ttk.Treeview(
            marco,
            columns=("estado", "descripcion"),
            show="headings",
            style="TareaTree.Treeview",
            selectmode="browse"  # Selección de una sola fila a la vez
        )
        # Definición de encabezados de columna
        self.treeview.heading("estado",      text="Estado")
        self.treeview.heading("descripcion", text="Descripción de la Tarea")
        # Anchos de columna: "estado" fijo, "descripción" expande
        self.treeview.column("estado",      width=110, anchor=tk.CENTER, stretch=False)
        self.treeview.column("descripcion", width=400, anchor=tk.W,      stretch=True)

        # Scrollbar vertical para la lista
        scrollbar = ttk.Scrollbar(
            marco, orient=tk.VERTICAL, command=self.treeview.yview
        )
        self.treeview.configure(yscrollcommand=scrollbar.set)

        self.treeview.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Etiquetas de estilo para filas normales y completadas
        self.treeview.tag_configure(
            "completada",
            foreground=self.COLOR_TEXTO_GRIS,
            background=self.COLOR_COMPLETADA
        )
        self.treeview.tag_configure(
            "pendiente",
            foreground=self.COLOR_TEXTO,
            background=self.COLOR_PANEL
        )

    def _crear_barra_botones(self, padre):
        """Crea la barra con los botones de acción sobre tareas seleccionadas."""
        marco = tk.Frame(padre, bg=self.COLOR_FONDO)
        marco.pack(fill=tk.X, pady=(0, 10))

        # Botón "Marcar Completada"
        self.btn_completar = tk.Button(
            marco,
            text="✓  Marcar Completada",
            font=self.FUENTE_BOTON,
            bg=self.COLOR_EXITO,
            fg="#1E1E2E",
            activebackground="#C3FAB8",
            relief=tk.FLAT,
            cursor="hand2",
            padx=14,
            pady=7,
            command=self._accion_completar_tarea  # Evento de clic
        )
        self.btn_completar.pack(side=tk.LEFT, padx=(0, 8))

        # Botón "Eliminar"
        self.btn_eliminar = tk.Button(
            marco,
            text="🗑  Eliminar",
            font=self.FUENTE_BOTON,
            bg=self.COLOR_PELIGRO,
            fg="#1E1E2E",
            activebackground="#FFB3C1",
            relief=tk.FLAT,
            cursor="hand2",
            padx=14,
            pady=7,
            command=self._accion_eliminar_tarea  # Evento de clic
        )
        self.btn_eliminar.pack(side=tk.LEFT)

        # Hint de teclado al lado derecho
        tk.Label(
            marco,
            text="↵ Enter para añadir  •  Doble clic para completar",
            font=("Segoe UI", 9),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_GRIS
        ).pack(side=tk.RIGHT)

    def _crear_barra_estado(self, padre):
        """Crea la barra de estado/mensaje en la parte inferior."""
        self.lbl_estado = tk.Label(
            padre,
            text="Listo. Escribe una tarea y presiona Enter o haz clic en '+ Añadir'.",
            font=("Segoe UI", 9, "italic"),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_GRIS,
            anchor=tk.W
        )
        self.lbl_estado.pack(fill=tk.X)

    # ---------------------------------------------------------------
    # REGISTRO DE EVENTOS (.bind) — PUNTO CLAVE DE LA TAREA
    # ---------------------------------------------------------------
    def _registrar_eventos(self):
        """
        Registra todos los manejadores de eventos de teclado y ratón.
        
        Decisión de diseño: centralizamos todos los .bind() aquí para
        tener un único lugar de referencia de los eventos de la app,
        en lugar de dispersarlos por todo el constructor.
        """
        # EVENTO DE TECLADO: presionar <Return> en el Entry agrega la tarea.
        # Esto evita que el usuario tenga que usar el ratón para el flujo principal.
        self.entry_descripcion.bind("<Return>", self._evento_enter_agregar)

        # EVENTO DE RATÓN (Opcional/Extra): doble clic en un ítem del Treeview
        # marca la tarea como completada, sin necesidad de usar botones.
        self.treeview.bind("<Double-1>", self._evento_doble_clic_completar)

        # Efecto hover en botones (visual feedback con enter/leave del ratón)
        self._registrar_hover(self.btn_agregar,   self.COLOR_ACENTO,  self.COLOR_ACENTO_HOVER)
        self.btn_eliminar.bind("<Enter>", lambda e: self.btn_eliminar.config(bg="#FFB3C1"))
        self.btn_eliminar.bind("<Leave>", lambda e: self.btn_eliminar.config(bg=self.COLOR_PELIGRO))

    def _registrar_hover(self, boton, color_normal, color_hover):
        """Aplica efecto hover a un botón dado."""
        boton.bind("<Enter>", lambda e: boton.config(bg=color_hover))
        boton.bind("<Leave>", lambda e: boton.config(bg=color_normal))

    # ---------------------------------------------------------------
    # MANEJADORES DE EVENTOS — responden a acciones del usuario
    # ---------------------------------------------------------------
    def _evento_enter_agregar(self, event):
        """
        Manejador del evento <Return> en el Entry.
        Llamado automáticamente por Tkinter cuando el usuario presiona Enter.
        
        Args:
            event: Objeto de evento de Tkinter (no se usa directamente).
        """
        self._accion_agregar_tarea()

    def _evento_doble_clic_completar(self, event):
        """
        Manejador del evento <Double-1> (doble clic) en el Treeview.
        Marca la tarea seleccionada como completada.
        
        Args:
            event: Objeto de evento con información del clic del ratón.
        """
        # Verificamos que el doble clic fue sobre un ítem real (no el encabezado)
        region = self.treeview.identify("region", event.x, event.y)
        if region == "cell":
            self._accion_completar_tarea()

    # ---------------------------------------------------------------
    # ACCIONES — delegan al servicio y actualizan la vista
    # ---------------------------------------------------------------
    def _accion_agregar_tarea(self):
        """
        Acción de agregar: obtiene el texto del Entry, lo envía al
        servicio y refresca la lista.
        """
        descripcion = self.entry_descripcion.get().strip()

        # Ignoramos si el texto es el placeholder o está vacío
        if not descripcion or descripcion.startswith("✏️"):
            self._mostrar_estado("⚠️  Escribe una descripción antes de añadir.", error=True)
            self.entry_descripcion.focus()
            return

        try:
            # Delegamos la lógica al servicio (capa de negocio)
            self.servicio.agregar_tarea(descripcion)
            self._limpiar_entry()
            self._refrescar_lista()
            self._mostrar_estado(f"✅  Tarea añadida: '{descripcion}'")
        except ValueError as e:
            messagebox.showwarning("Campo vacío", str(e))

    def _accion_completar_tarea(self):
        """
        Acción de completar: obtiene el ID de la tarea seleccionada,
        llama al servicio y actualiza el feedback visual en la fila.
        """
        seleccion = self.treeview.selection()
        if not seleccion:
            self._mostrar_estado("⚠️  Selecciona una tarea de la lista primero.", error=True)
            return

        # El iid del ítem en el Treeview ES directamente el ID de la tarea
        tarea_id = int(seleccion[0])

        tarea = self.servicio.completar_tarea(tarea_id)
        if tarea:
            self._refrescar_lista()
            self._mostrar_estado(f"✅  Tarea '{tarea.descripcion}' marcada como completada.")
        else:
            self._mostrar_estado("ℹ️  Esta tarea ya estaba completada.")

    def _accion_eliminar_tarea(self):
        """
        Acción de eliminar: pide confirmación y llama al servicio para
        eliminar la tarea seleccionada.
        """
        seleccion = self.treeview.selection()
        if not seleccion:
            self._mostrar_estado("⚠️  Selecciona una tarea de la lista primero.", error=True)
            return

        descripcion_mostrada = self.treeview.item(seleccion[0], "values")[1]
        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Eliminar la tarea?\n\n'{descripcion_mostrada}'"
        )
        if not confirmar:
            return

        # Extraemos el ID real de la tarea usando el iid del Treeview
        tarea_id = int(seleccion[0])
        eliminada = self.servicio.eliminar_tarea(tarea_id)
        if eliminada:
            self._refrescar_lista()
            self._mostrar_estado(f"🗑️  Tarea '{descripcion_mostrada}' eliminada.")

    # ---------------------------------------------------------------
    # MÉTODOS AUXILIARES DE LA VISTA
    # ---------------------------------------------------------------
    def _refrescar_lista(self):
        """
        Limpia y vuelve a poblar el Treeview con los datos actuales del servicio.
        
        Decisión de diseño: reconstruir la lista completa cada vez es simple
        y suficiente para esta escala. En apps con miles de ítems se usaría
        actualización diferencial.
        """
        # Eliminamos todos los ítems actuales del Treeview
        for item in self.treeview.get_children():
            self.treeview.delete(item)

        # Obtenemos la lista actualizada del servicio y la mostramos
        tareas = self.servicio.listar_tareas()
        for tarea in tareas:
            # FEEDBACK VISUAL: icono y texto diferente según estado
            if tarea.estado_completado:
                icono_estado = "✓ Hecho"
                descripcion_visual = f"[HECHO]  {tarea.descripcion}"
                tag = "completada"
            else:
                icono_estado = f"◻ #{tarea.id}"
                descripcion_visual = tarea.descripcion
                tag = "pendiente"

            # Insertamos la fila; usamos el ID de la tarea como iid para recuperarlo luego
            self.treeview.insert(
                "",
                tk.END,
                iid=str(tarea.id),                               # ID único del ítem
                values=(icono_estado, descripcion_visual),       # Columnas visibles
                tags=(tag,)                                      # Estilo visual de la fila
            )

        # Actualizar contador del encabezado
        total = len(tareas)
        completadas = sum(1 for t in tareas if t.estado_completado)
        self.lbl_contador.config(
            text=f"{total} {'tarea' if total == 1 else 'tareas'} · {completadas} completadas"
        )

    def _mostrar_estado(self, mensaje: str, error: bool = False):
        """Actualiza el texto de la barra de estado inferior."""
        color = self.COLOR_PELIGRO if error else self.COLOR_EXITO
        self.lbl_estado.config(text=mensaje, fg=color)
        # Volver al color neutro después de 4 segundos
        self.root.after(4000, lambda: self.lbl_estado.config(
            text="Listo.",
            fg=self.COLOR_TEXTO_GRIS
        ))

    def _limpiar_entry(self):
        """Limpia el campo de entrada y restaura el placeholder."""
        self.entry_descripcion.delete(0, tk.END)
        self.entry_descripcion.focus()

    def _configurar_placeholder(self, entry: tk.Entry, texto: str):
        """
        Simula el comportamiento de placeholder en un widget Entry.
        Tkinter no tiene placeholder nativo, así que usamos FocusIn/FocusOut.
        """
        entry.insert(0, texto)
        entry.config(fg=self.COLOR_TEXTO_GRIS)

        def al_enfocar(event):
            if entry.get() == texto:
                entry.delete(0, tk.END)
                entry.config(fg=self.COLOR_TEXTO)

        def al_desenfocar(event):
            if not entry.get():
                entry.insert(0, texto)
                entry.config(fg=self.COLOR_TEXTO_GRIS)

        entry.bind("<FocusIn>",  al_enfocar)
        entry.bind("<FocusOut>", al_desenfocar)
