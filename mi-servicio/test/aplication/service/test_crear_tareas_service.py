from mi_servicio.application.service.services import CrearTareaService
from mi_servicio.application.dto.command.tarea_command import TareaNueva
from mi_servicio.application.dto.result.tarea_result import TareaResult
from mi_servicio.domain.model.tarea import Tarea

class TareaRepositoryFake():
    def guardar(self, tarea: Tarea) -> Tarea:
        tarea.id = 1
        return tarea

def test_cuando_creo_tarea_obtengo_tarea_result():
    # Arrange
    titulo = "Estudiar doble de prueba"
    tarea_nueva = TareaNueva(titulo=titulo, hecha=False)
    repositorio = TareaRepositoryFake()
    service = CrearTareaService(repository=repositorio)

    # Act
    tarea_result: TareaResult = service.crear_tarea(tarea_nueva)

    # Assert
    assert tarea_result.id == 1
    assert tarea_result.hecha is False
    assert tarea_result.titulo == titulo
