from src.limpieza import (
    cargar_datos,
    manejar_nulos,
    estandarizar_texto,
    limpieza_especifica_cantidad
)

# Cargar datos
df_clientes = cargar_datos('data/clientes.csv')
df_ventas = cargar_datos('data/ventas.csv')

# Diagnóstico
print("\n--- INFO CLIENTES ---")
df_clientes.info()

print("\n--- INFO VENTAS ---")
df_ventas.info()

# Limpieza
df_clientes = estandarizar_texto(df_clientes, 'Ciudad')
df_ventas = manejar_nulos(df_ventas, 'Cantidad', 0)
df_ventas = limpieza_especifica_cantidad(df_ventas)

# Merge
df_completo = df_ventas.merge(df_clientes, on='ID_Cliente', how='left')

print("\n--- DATAFRAME COMBINADO ---")
print(df_completo)

# GroupBy
ventas_por_ciudad = df_completo.groupby('Ciudad')['Cantidad'].sum()

print("\n--- VENTAS TOTALES POR CIUDAD ---")
print(ventas_por_ciudad)
