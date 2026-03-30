# 📋 Lista de Tareas — Semana 15

Aplicación de escritorio GUI desarrollada con **Tkinter** y arquitectura modular por capas.

---

## 🗂️ Estructura del Proyecto

```
lista_tareas_app/
│
├── main.py                  # Orquestador y punto de arranque
├── modelos/
│   ├── __init__.py
│   └── tarea.py             # Clase Tarea (id, descripcion, estado_completado)
├── servicios/
│   ├── __init__.py
│   └── tarea_servicio.py    # Lógica: agregar, completar, eliminar, listar
└── ui/
    ├── __init__.py
    └── app_tkinter.py       # Interfaz, diseño y captura de eventos
```

---

## ▶️ Cómo Ejecutar

```bash
# Desde la carpeta raíz del proyecto:
python main.py
```

> Requiere Python 3.10+ (Tkinter viene incluido con Python en Windows/macOS).
> En Linux: `sudo apt-get install python3-tk`

---

## ✨ Funcionalidades

| Función              | Cómo usarla                                    |
|----------------------|------------------------------------------------|
| Añadir tarea         | Escribe en el campo y presiona **Enter** o **+ Añadir** |
| Marcar completada    | Selecciona la tarea → **✓ Marcar Completada** o **doble clic** |
| Eliminar tarea       | Selecciona la tarea → **🗑 Eliminar** (pide confirmación) |

---

## 🎯 Eventos Implementados con `.bind()`

```python
# Evento de teclado — añadir tarea con Enter
self.entry_descripcion.bind("<Return>", self._evento_enter_agregar)

# Evento de ratón — doble clic para completar (Extra)
self.treeview.bind("<Double-1>", self._evento_doble_clic_completar)

# Hover en botones (FeedBack visual)
boton.bind("<Enter>", lambda e: boton.config(bg=color_hover))
boton.bind("<Leave>", lambda e: boton.config(bg=color_normal))

# Placeholder en Entry
entry.bind("<FocusIn>",  al_enfocar)
entry.bind("<FocusOut>", al_desenfocar)
```

---

## 📦 Empaquetado con PyInstaller

### Instalación de PyInstaller
```bash
pip install pyinstaller
```

### Generar ejecutable (sin consola, archivo único)
```bash
# Desde la carpeta raíz del proyecto:
pyinstaller --noconsole --onefile --name TkListaTareas main.py
```

### Flags explicados
| Flag          | Descripción                                         |
|---------------|-----------------------------------------------------|
| `--noconsole` | No muestra ventana de consola al ejecutar           |
| `--onefile`   | Empaqueta todo en un único archivo `.exe`           |
| `--name`      | Nombre del ejecutable generado                      |

### Resultado
El ejecutable se genera en: `dist/TkListaTareas.exe` (Windows) o `dist/TkListaTareas` (Linux/macOS)

---

## 🏛️ Arquitectura por Capas

```
┌────────────────────────────────────┐
│         UI (app_tkinter.py)        │  ← Solo presenta datos y captura eventos
│   Tkinter Widgets + .bind()        │
└──────────────┬─────────────────────┘
               │ Llama métodos públicos
               ▼
┌────────────────────────────────────┐
│     SERVICIOS (tarea_servicio.py)  │  ← Toda la lógica de negocio
│   agregar / completar / eliminar   │
└──────────────┬─────────────────────┘
               │ Crea y manipula
               ▼
┌────────────────────────────────────┐
│        MODELO (tarea.py)           │  ← Solo estructura de datos
│   id | descripcion | completado    │
└────────────────────────────────────┘
```
