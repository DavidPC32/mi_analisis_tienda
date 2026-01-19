import pandas as pd

def cargar_datos(ruta):
##Carga un archivo CSV y retorna un DataFrame
    return pd.read_csv(ruta)

def manejar_nulos(df, columna, valor=0):
##Rellena valores nulos en una columna específica
    df[columna] = df[columna].fillna(valor)
    return df

def estandarizar_texto(df, columna):
##Convierte texto a minúsculas y elimina espacios extra
    df[columna] = df[columna].str.strip().str.lower()
    return df

def limpieza_especifica_cantidad(df):
##Convierte la columna Cantidad a entero
    df['Cantidad'] = df['Cantidad'].astype(int)
    return df
