from abc import ABC, abstractmethod
from typing import Protocol

from mi_servicio.application.dto.command.tarea_command import TareaNueva
from mi_servicio.application.dto.result.tarea_result import TareaResult


class CrearTareaUseCase(Protocol):
    def crear_tarea(self, tarea: TareaNueva) -> TareaResult:
        pass

class BuscarTareaUseCase(Protocol):
    def buscar_tarea(self, id: int) -> TareaResult:
        pass

class ListarTareasUseCase(ABC):
    @abstractmethod 
    def listar_tareas(self) -> list[TareaResult]:
        pass

class EliminarTareaUseCase(Protocol):
    def eliminar_tarea(self, id: int) -> None: ...

class ModificarTareaUseCase(Protocol):
    def modificar_tarea(self, id: int, tarea_nueva: TareaNueva) -> TareaResult: ...