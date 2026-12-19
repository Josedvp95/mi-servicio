from mi_servicio.domain.repository.tarea_repository import TareaRepository
from mi_servicio.domain.exception.exception import TareaNoEncontrada
from mi_servicio.application.use_case.use_case import BuscarTareaUseCase, CrearTareaUseCase, ListarTareasUseCase, EliminarTareaUseCase, ModificarTareaUseCase 

from mi_servicio.application.dto.command.tarea_command import TareaNueva
from mi_servicio.application.dto.result.tarea_result import TareaResult
from mi_servicio.domain.model.tarea import Tarea

class CrearTareaService(CrearTareaUseCase):
    tarea_repository: TareaRepository

    def __init__(self, repository: TareaRepository):
        self.tarea_repository = repository

    def crear_tarea(self, tarea_nueva: TareaNueva) -> TareaResult:
        tarea: Tarea = Tarea(tarea_nueva.titulo, tarea_nueva.hecha)
        tarea_creada: Tarea = self.tarea_repository.guardar(tarea)
        return TareaResult(tarea_creada.titulo, tarea_creada.hecha, tarea_creada.id)


class BuscarTareaService(BuscarTareaUseCase):
    tarea_repository: TareaRepository

    def __init__(self, repository: TareaRepository):
            self.tarea_repository = repository

    def buscar_tarea(self, id: int) -> TareaResult:
        tarea: Tarea | None = self.tarea_repository.buscar_por_id(id)
        if tarea is None:
            raise TareaNoEncontrada(id)
        
        return TareaResult(titulo=tarea.titulo, 
                           hecha=tarea.hecha, 
                           id=tarea.id)

class ListarTareasService(ListarTareasUseCase):
    tarea_repository: TareaRepository

    def __init__(self, repository: TareaRepository):
        self.tarea_repository = repository

    def listar_tareas(self) -> list[TareaResult]:
        tareas: list[Tarea] = self.tarea_repository.buscar_todas()
        return [TareaResult(titulo=tarea.titulo, hecha=tarea.hecha, id=tarea.id) for tarea in tareas]

class EliminarTareaService(EliminarTareaUseCase):
    tarea_repository: TareaRepository

    def __init__(self, repository: TareaRepository):
        self.tarea_repository = repository

    def eliminar_tarea(self, id: int) -> None:
        tarea: Tarea | None = self.tarea_repository.buscar_por_id(id)
        if tarea is None:
            raise TareaNoEncontrada(id)
        self.tarea_repository.eliminar(tarea)

class ModificarTareaService(ModificarTareaUseCase):
    tarea_repository: TareaRepository

    def __init__(self, repository: TareaRepository):
        self.tarea_repository = repository

    def modificar_tarea(self, id: int, tarea_nueva: TareaNueva) -> TareaResult:
        tarea_actual: Tarea | None = self.tarea_repository.buscar_por_id(id)
        if tarea_actual is None:
            raise TareaNoEncontrada(id)

        tarea_modificada: Tarea = Tarea(tarea_nueva.titulo, tarea_nueva.hecha)
        tarea_guardada: Tarea = self.tarea_repository.actualizar(tarea_actual, tarea_modificada)
        return TareaResult(titulo=tarea_guardada.titulo, hecha=tarea_guardada.hecha, id=tarea_guardada.id)