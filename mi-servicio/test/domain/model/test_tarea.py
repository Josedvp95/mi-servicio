from mi_servicio.domain.model.tarea import Tarea 

def test_completar_tarea_marca_hecha_como_verdadera():
    # Arrange
    tarea = Tarea(titulo="Tarea de prueba", hecha=False)

    # Act
    tarea.completar()

    # Assert
    assert tarea.hecha is True

def test_crear_tarea_asigna_valores_correspondientes():
    #Act
    tarea = Tarea(titulo="Estudiar Python", hecha=False, id=1)

    # Assert
    assert tarea.hecha is False
    assert tarea.titulo == "Estudiar Python"
    assert tarea.id == 1
