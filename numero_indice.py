import pandas as pd

df_pais = pd.read_excel("expo_fruta.xls", sheet_name="Por Pais", header=6)
df_fruta = pd.read_excel("expo_fruta.xls", sheet_name="Por Fruta", header=6)

df_pais.columns = df_pais.columns.map(lambda x: f"{x}_pais" if x != "País" else x)
df_fruta.columns = df_fruta.columns.map(lambda x: f"{x}_fruta" if x != "Especie/Producto" else x)


df = pd.concat([df_pais, df_fruta], axis=1)
df.columns = df.columns.str.strip()

columnas_años = [str(año) for año in range(2010, 2021)]

###NUMERO INDICE 

columnas_numericas = [col for col in df.columns if any(año in col for año in columnas_años)]

for col in columnas_numericas:
    df[col] = pd.to_numeric(df[col], errors='coerce')

totales_por_año = {}
for año in columnas_años:
    cols_del_año = [col for col in df.columns if col.startswith(año)]
    if cols_del_año:
        totales_por_año[año] = df[cols_del_año].sum().sum()

totales_por_año = pd.Series(totales_por_año)


if "2016" in totales_por_año:
    base_2016 = totales_por_año["2016"]
    numero_indice = (totales_por_año / base_2016) * 100

    print("Número índice (base 2016 = 100) para cada año:")
    print(numero_indice)
else:
    print("❌ Error: no se encontró la base 2016.")


###Nota: Me ayude para esta tarea con Chat GPT
