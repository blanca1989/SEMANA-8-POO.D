import os
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


# 1. MODELO DE DATOS
@dataclass
class Usuario:
    """Representa al estudiante responsable del proyecto."""
    nombre: str
    email: str
    telefono: str


# 2. INFRAESTRUCTURA DE NOTIFICACIONES (Abstracción)
class CanalNotificacion(ABC):
    """Interfaz abstracta para definir el contrato de notificación."""

    @abstractmethod
    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        pass


class CanalEmail(CanalNotificacion):
    """Implementación de notificación por correo electrónico."""

    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        print(f"\n[SISTEMA] Email enviado a {usuario.email}: {mensaje}")


class CanalSMS(CanalNotificacion):
    """Implementación de notificación por mensaje de texto."""

    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        print(f"\n[SISTEMA] SMS enviado a {usuario.telefono}: {mensaje}")


# 3. COMPONENTE ADICIONAL: GESTIÓN DE LOGS (Personalización)
class HistorialActividad:
    """Clase de utilidad para registrar qué archivos han sido consultados."""

    def __init__(self):
        self.registros = []

    def registrar(self, detalle: str):
        self.registros.append(detalle)
        print(f"   > Log: {detalle}")


# 4. DASHBOARD PRINCIPAL
class Dashboard:
    """
    Clase central para organizar y explorar proyectos POO.
    Permite la navegación dinámica por carpetas de unidades.
    """

    def __init__(self, usuario: Usuario, notificador: CanalNotificacion):
        self.usuario = usuario
        self.notificador = notificador
        self.historial = HistorialActividad()  # Nueva funcionalidad
        self.ruta_base = os.path.dirname(__file__)

    def mostrar_encabezado(self):
        """Genera una interfaz visual clara en consola."""
        print("\n" + "╔" + "═" * 58 + "╗")
        print(f"║  GESTOR DE PROYECTOS POO - ESTUDIANTE: {self.usuario.nombre.upper():<13} ║")
        print(f"║  Notificando vía: {type(self.notificador).__name__:<38} ║")
        print("╚" + "═" * 58 + "╝")

    def obtener_unidades(self) -> List[str]:
        """Escanea el directorio base buscando carpetas de Unidades."""
        return sorted([d for d in os.listdir(self.ruta_base)
                       if os.path.isdir(os.path.join(self.ruta_base, d))
                       and d.startswith("Unidad")])

    def mostrar_codigo(self, ruta_archivo: str):
        """Lee el contenido de un script y dispara una notificación."""
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as f:
                nombre_f = os.path.basename(ruta_archivo)
                # Aplicamos polimorfismo y registro de actividad
                self.notificador.enviar(self.usuario, f"Abriendo {nombre_f}")
                self.historial.registrar(f"Consulta de {nombre_f}")

                print(f"\n--- CONTENIDO DE {nombre_f.upper()} ---")
                print(f.read())
                print("-" * 40)
        except Exception as e:
            print(f"Error de lectura: {e}")

    def ejecutar(self):
        """Lógica de navegación principal."""
        while True:
            self.mostrar_encabezado()
            unidades = self.obtener_unidades()

            if not unidades:
                print("No se encontraron carpetas 'Unidad X'.")

            for i, u in enumerate(unidades, 1):
                print(f"{i}. Explorar {u}")
            print("0. Salir del sistema")

            opcion = input("\nSeleccione una opción: ")
            if opcion == '0': break

            try:
                idx = int(opcion) - 1
                if 0 <= idx < len(unidades):
                    self._gestionar_sub_menu(unidades[idx])
            except ValueError:
                print("Error: Ingrese solo números.")

    def _gestionar_sub_menu(self, unidad_nombre: str):
        """Maneja la lista de archivos dentro de una unidad específica."""
        ruta_u = os.path.join(self.ruta_base, unidad_nombre)
        scripts = [f for f in os.listdir(ruta_u) if f.endswith('.py')]

        print(f"\n--- SCRIPTS EN {unidad_nombre} ---")
        for i, s in enumerate(scripts, 1):
            print(f"  {i}. {s}")

        sel = input("\nSeleccione archivo (o Enter para volver): ")
        if sel.isdigit():
            idx = int(sel) - 1
            if 0 <= idx < len(scripts):
                self.mostrar_codigo(os.path.join(ruta_u, scripts[idx]))
                input("\nPresione Enter para continuar...")


# 5. PUNTO DE ENTRADA
if __name__ == "__main__":
    # Adaptación personalizada con datos de usuario 'cat'
    usuario_estudiante = Usuario(nombre="cat", email="cat@uea.edu.ec", telefono="cat-555-0101")

    # Podemos cambiar fácilmente a CanalSMS() gracias al polimorfismo
    sistema_notif = CanalEmail()

    app = Dashboard(usuario_estudiante, sistema_notif)
    app.ejecutar()