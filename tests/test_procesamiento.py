"""Pruebas unitarias para el módulo src.procesamiento utilizando pytest."""

import pandas as pd
import pytest

from src.procesamiento import calcular_metricas_ventas


def test_calculo_ventas():
    """Verifica que total, promedio y cantidad coincidan con valores conocidos."""
    df_prueba = pd.DataFrame({
        "producto": ["Laptop", "Mouse", "Teclado", "Monitor"],
        "monto": [1000.0, 50.0, 150.0, 400.0],
    })

    resultado = calcular_metricas_ventas(df_prueba)

    assert resultado["total_ventas"] == 1600.0
    assert resultado["promedio_ventas"] == 400.0
    assert resultado["cantidad_ventas"] == 4


def test_dataframe_vacio():
    """Evalúa que un DataFrame sin registros retorne métricas en cero."""
    df_vacio = pd.DataFrame(columns=["producto", "monto"])

    resultado = calcular_metricas_ventas(df_vacio)

    assert resultado == {
        "total_ventas": 0.0,
        "promedio_ventas": 0.0,
        "cantidad_ventas": 0,
    }


def test_valores_nulos_en_monto():
    """Verifica que los valores nulos (NaN) se ignoren correctamente en el cálculo."""
    df_nulos = pd.DataFrame({
        "producto": ["A", "B", "C"],
        "monto": [100.0, None, 200.0],
    })

    resultado = calcular_metricas_ventas(df_nulos)

    assert resultado["total_ventas"] == 300.0
    assert resultado["promedio_ventas"] == 150.0
    assert resultado["cantidad_ventas"] == 2


def test_columnas_faltantes():
    """Verifica que se lance ValueError si falta la columna requerida 'monto'."""
    df_invalido = pd.DataFrame({"producto": ["A", "B"], "precio": [10.0, 20.0]})

    with pytest.raises(ValueError, match="columna requerida"):
        calcular_metricas_ventas(df_invalido)


def test_tipo_dato_invalido():
    """Verifica que se lance TypeError si la entrada no es un DataFrame."""
    with pytest.raises(TypeError, match="DataFrame de pandas"):
        calcular_metricas_ventas([100, 200, 300])