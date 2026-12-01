# -----------------------------------------------------------------------------
# Buli Notes Simple - Main entry
# Punto de entrada del plugin. Registra el docker en Krita.
# -----------------------------------------------------------------------------
from krita import Krita, DockWidgetFactory, DockWidgetFactoryBase
from .docker import BuliNotesDocker

# Metadatos (Krita los lee para el listado de plugins)
__version__ = "1.2.0"

DOCKER_ID = "bulinotes_simple_dock"

instance = Krita.instance()

# Si el plugin ya estaba cargado, desregistramos el docker anterior
try:
    if hasattr(instance, "removeDockWidgetFactory"):
        instance.removeDockWidgetFactory(DOCKER_ID)
except Exception as e:
    print(f"[BuliNotes] No se pudo desregistrar el docker: {e}")

dock_factory = DockWidgetFactory(
    DOCKER_ID,
    DockWidgetFactoryBase.DockRight,
    BuliNotesDocker
)
instance.addDockWidgetFactory(dock_factory)
instance.addDockWidgetFactory(dock_factory)