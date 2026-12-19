import pytest

from mi_servicio.application.service.services import BuscarTareaService
from mi_servicio.domain.model.tarea import Tarea
from mi_servicio.domain.exception.exception import TareaNoEncontrada

class TareaRepositoryFake():
    def buscar_por_id(self, id: int) -> Tarea | None:
        if id == 1:
            return Tarea(titulo="Tarea", hecha=False, id=1)
        else:
            return None

def test_buscar_id_retorna_tarea_encontrada():
    # Arrange    repositorio = TareaRepositoryFake()
    servicio = BuscarTareaService(TareaRepositoryFake())

    # Act
    tarea_result = servicio.buscar_tarea(1)

    # Assert
    assert tarea_result.id == 1
    assert tarea_result.hecha is False
    assert tarea_result.titulo == "Tarea"

def test_buscar_id_lanza_excepcion_cuando_no_encuentra_tarea():
    # Arrange
    servicio = BuscarTareaService(TareaRepositoryFake())

    with pytest.raises(TareaNoEncontrada, match="No se encontró la tarea con el id: 2"):
        # Act
        servicio.buscar_tarea(2)