"""Módulo de procesamiento de datos para el cálculo de métricas de ventas.

Este módulo contiene funciones validadas y documentadas para transformar
registros tabulares de ventas en indicadores clave de rendimiento (KPIs).
"""

import pandas as pd


def calcular_metricas_ventas(df: pd.DataFrame) -> dict:
    """Calcula las métricas principales de ventas a partir de un DataFrame.

    Procesa la columna ``monto`` del DataFrame proporcionado para obtener el
    total acumulado, el ticket promedio y la cantidad de transacciones válidas.
    Ignora registros con valores nulos en la columna ``monto`` y maneja de forma
    segura DataFrames vacíos.

    Args:
        df (pd.DataFrame): DataFrame de pandas que debe contener al menos la
            columna numérica ``monto`` con el valor de cada venta.

    Returns:
        dict: Diccionario con tres claves:
            - ``total_ventas`` (float): Suma total de las ventas redondeada a 2 decimales.
            - ``promedio_ventas`` (float): Promedio por venta redondeado a 2 decimales.
            - ``cantidad_ventas`` (int): Número total de registros de ventas válidos.

    Raises:
        TypeError: Si el argumento ``df`` no es una instancia de ``pd.DataFrame``.
        ValueError: Si la columna requerida ``monto`` no existe en el DataFrame
            o si contiene valores no numéricos que no pueden convertirse.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("El parámetro 'df' debe ser un DataFrame de pandas.")

    columna_requerida = "monto"
    if columna_requerida not in df.columns:
        raise ValueError(
            f"El DataFrame no contiene la columna requerida: '{columna_requerida}'."
        )

    if df.empty:
        return {
            "total_ventas": 0.0,
            "promedio_ventas": 0.0,
            "cantidad_ventas": 0,
        }

    # Filtrar valores nulos en la columna de monto
    montos_validos = df[columna_requerida].dropna()

    if montos_validos.empty:
        return {
            "total_ventas": 0.0,
            "promedio_ventas": 0.0,
            "cantidad_ventas": 0,
        }

    if not pd.api.types.is_numeric_dtype(montos_validos):
        raise ValueError("La columna 'monto' debe contener únicamente valores numéricos.")

    total_ventas = round(float(montos_validos.sum()), 2)
    promedio_ventas = round(float(montos_validos.mean()), 2)
    cantidad_ventas = int(montos_validos.count())

    return {
        "total_ventas": total_ventas,
        "promedio_ventas": promedio_ventas,
        "cantidad_ventas": cantidad_ventas,
    }