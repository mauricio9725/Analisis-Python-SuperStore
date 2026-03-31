import pandas as pd
import numpy as np

dfinicial = pd.read_csv(r"c:\Users\Digital11\Desktop\BigQuery\SuperStoreOrders.csv")

print(dfinicial)

print("Shape:", dfinicial.shape)

print("Columns", dfinicial.columns.to_list())
print(dfinicial.head(10))
print(dfinicial.isna().sum())
print(dfinicial.dtypes)

df = dfinicial.replace(r"^\s*$", np.nan, regex=True)


##Arreglar order_id
df["order_id"] = df["order_id"].astype("string").str.strip()

##Arreglar order_date

##Forma sencilla
##raw = dfinicial["order_date"].astype("string").str.strip()

##parsed = pd.to_datetime(raw, errors="coerce", dayfirst=True)

##mask_fallo = raw.notna() & parsed.isna()
##print("Fallos:", mask_fallo.sum())
##print(raw[mask_fallo].head(20).to_list())

##df["order_date"] = parsed

raw = dfinicial["order_date"].astype("string").str.strip()

d_slash = pd.to_datetime(raw, format="%d/%m/%Y", errors="coerce")
d_dash  = pd.to_datetime(raw, format="%d-%m-%Y", errors="coerce")

df["order_date"] = d_slash.fillna(d_dash)

mask_fallo = raw.notna() & df["order_date"].isna()
print("Fallos finales:", mask_fallo.sum())
print("Ejemplos fallos:", raw[mask_fallo].head(20).to_list())
print(df["order_date"].dtype)

print(df.dtypes)

##Areglar ship_date

print (df["ship_date"].head(10))

raw = df["ship_date"].astype("string").str.strip()
d_slash_s = pd.to_datetime(raw, format="%d/%m/%Y", errors="coerce")
df_dash_s = pd.to_datetime(raw, format="%d-%m-%Y", errors="coerce")

df["ship_date"] = d_slash_s.fillna(df_dash_s)
mask_fallo = raw.notna() & df["ship_date"].isna()   
 
bien = df["ship_date"].notna().sum()

print("Estan bien:", bien)
print("Estan mal: ", mask_fallo.sum())
print("Ejemplos fallos:", raw[mask_fallo].head(20).to_list())
print(df.dtypes)


##Areglar ship_date

print(df["ship_mode"].head(10))
df["ship_mode"] = df["ship_mode"].astype("string").str.strip()
print(df.dtypes)

##Arreglar customer_name","segment","state","country","market","region
print(df[["customer_name","segment","state","country","market","region", "product_id","category","sub_category","product_name"]].head(10))

col = df[["customer_name","segment","state","country","market","region", "product_id","category","sub_category","product_name"]]

for c in col:
    df[c] = df[c].astype("string").str.strip().str.title()

print(df.dtypes)

##Arreglar sales

print(df["sales"].head(10))
df["sales"] = df["sales"].astype("string").str.strip().str.title().str.replace(",","",regex=False)
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df["sales"] = df["sales"].astype("float64")
print(df["sales"].head(10))
print(df.dtypes)

##Arreglar order_priority
print(df["order_priority"].head(10))
df["order_priority"] = df["order_priority"].astype("string").str.strip().str.title()
print(df["order_priority"].head(10))
print(df.dtypes)

##Revisar Duplicados
duplicados = df.duplicated().sum()
print("los duplicados son:", duplicados)
df = df.drop_duplicates()

##Variables de Fecha
df["order_month"] = df["order_date"].dt.month
df["order_year"] = df["order_date"].dt.year
df["order__month_year"] = df["order_date"].dt.to_period("M")

print(df["order__month_year"].head(10))

##Manejo de nulos
print(df.isnull().sum())
indices_nulos = df[df["sales"].isnull()].index
ejemplos_nulos = dfinicial.loc[indices_nulos, ["order_id", "sales"]].head(10)
print(ejemplos_nulos)

##Columna util para consultas

df["dias_envio"] = (df["ship_date"] -  df["order_date"]).dt.days

##Reporte Final
print("Reporte Final")
print("El total de filas es: ",len(df))
print("Duplicados Eliminados: ", duplicados)
print("Total de nulos: ", len (indices_nulos))


##df.to_excel(r"c:\Users\Digital11\Desktop\BigQuery\SuperStoreOrders_clean.xlsx", index=False)
##-------------------------------------------------------------------------------------------------------
##Consultas

##1. ¿Cuál es el total de ventas por categoría (category)?

ventas_categoria = df.groupby("category")["sales"].sum().sort_values(ascending=False)
print(ventas_categoria)

##2. ¿Cuántos pedidos hay por segment?

pedidos_segment = df.groupby("segment")["order_id"].count().sort_values(ascending=False)
print(pedidos_segment)

##¿Cuál es el promedio de profit por region?

prom_profit = df.groupby("region")["profit"].mean().sort_values(ascending=False)
print(prom_profit)

##4. ¿Cuáles son los top 5 países (country) con más ventas?

paises_mas_ventas = (
    df.groupby("country")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(paises_mas_ventas)

##5. ¿Cuántos pedidos se hicieron por año (order_year)?

pedidos_year = df.groupby("order_year")["order_id"].count().sort_values(ascending=False)
print(pedidos_year)

##🟡 5 CONSULTAS INTERMEDIAS
##6. ¿Cuál es el total de ventas Y profit por category? (dos métricas a la vez con .agg)
consulta_6 = (
    df.groupby("category")
    .agg(
        total_ventas = ("sales", "sum"),
        profit = ("profit","sum")
    )
    .sort_values(by="total_ventas", ascending=False)
)

print(consulta_6)


##7. ¿Cuáles son los top 3 sub_category con más pérdidas? (profit negativo)
filtro_perdida = df.groupby("sub_category")["profit"].sum()

top_sub_category_perdida = (
    filtro_perdida[filtro_perdida<0]
    .sort_values(ascending=True)
    .head(3)
)

print("sub categoria más perdida: ",top_sub_category_perdida)
##8. ¿Cuál es el promedio de días de envío (dias_envio) por ship_mode? (necesitas crear dias_envio primero)

df["dias_envio"] = (df["ship_date"] - df["order_date"]).dt.days

prom_dias_envio_ship_mode = (
    df.groupby("ship_mode")["dias_envio"].mean()
    .sort_values(ascending=False)
)

print(prom_dias_envio_ship_mode)
##9. ¿Qué porcentaje del total de ventas representa cada segment? (ventas por segment / ventas totales * 100)

total_ventas = df["sales"].sum()

ventas_segment = (
    df.groupby("segment")["sales"].sum()
)

porcentaje_segment =(
    (ventas_segment/total_ventas) * 100
).sort_values(ascending=False)

print(porcentaje_segment)

##10. ¿Cuáles son los top 5 clientes (customer_name) con mayor profit acumulado?
top_5_clientes = (
    df.groupby("customer_name")["profit"].sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_5_clientes)


##--------------------------------------------------------------------------------------------
##Avanzado

##11. Análisis Pareto real

##¿Qué porcentaje de clientes genera el 80% del profit total?

total_profit = df["profit"].sum()

porcentaje_profit = df.groupby("customer_name")["profit"].sum()

calculo_porcentaje =(
    (porcentaje_profit/total_profit)
).sort_values(ascending = False).cumsum()


clientes_80 = calculo_porcentaje[calculo_porcentaje <=0.8]

clientes_80_Q = len(clientes_80)

print("Cantidad clientes 80: ",clientes_80_Q)

total_clientes = df["customer_name"].nunique()

print("Total clientes: ",total_clientes)

porcentaje_clientes_80 = round((clientes_80_Q / total_clientes)* 100,2)

print("Porcentaje_Pareto_Clientes: ",porcentaje_clientes_80)


##12. ¿Cuál es el crecimiento porcentual de ventas año a año?
##(ventas 2012 vs 2011, 2013 vs 2012, etc.)

ventas_anual = df.groupby("order_year")["sales"].sum().sort_values(ascending=True)
print(ventas_anual)

crecimiento = ventas_anual.pct_change()*100
print(ventas_anual.round(2))

resultado = pd.DataFrame(
    {
        "Ventas": ventas_anual,
        "Crecimiento": crecimiento.round(2)
    }
)

print(resultado)

##13. ¿Qué mercado (market) tiene el mejor margen? (profit / ventas * 100)

market_margen = (
    df.groupby("market")
    .agg(
        ventas = ("sales", "sum"),
        profit = ("profit", "sum")
    )
    )
print(market_margen)

market_margen["% margen"] = (market_margen["profit"] / market_margen["ventas"])*100

print(market_margen)

##14. Top 5 productos con alto volumen pero profit negativo


productos_profit_negativo = df.groupby("product_name")["profit"].sum()

filtro_negativo =(
    productos_profit_negativo [ productos_profit_negativo < 0]
)

productos_cantidad = df.groupby("product_name")["quantity"].sum()

resultado = pd.DataFrame(
    {
        "profit": filtro_negativo,
        "cantidad": productos_cantidad.loc[filtro_negativo.index]
    }
)   

top_5 =  resultado.sort_values("cantidad", ascending = False).head(5)
print(top_5)

#15 "¿Cuál es el mes con más ventas históricamente y hay estacionalidad?"

mes_ventas = (
    df.groupby("order_month")["sales"].sum()
    .sort_values(ascending = False)
    ##.head(1)
)

print(mes_ventas)

import matplotlib.pyplot as plt

mes_ventas.sort_index().plot(kind="bar", color="steelblue")
plt.title("Ventas por mes histórico")
plt.xlabel("Mes")
plt.ylabel("Ventas")
plt.tight_layout()
plt.show()