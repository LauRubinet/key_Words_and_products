# Archivo en Python que crea la grafica de los registros que faltan y la guarda en Wiky
import csv
import matplotlib.pyplot as plt

CSV_FILE = "data/raw_data.csv"
OUTPUT_FILE = "estado-captura.png"

# Leer CSV
with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Identificar la columna contributors
column = next(
    (name for name in ["contributors", "contribuidores"]
     if name in (reader.fieldnames or [])),
    None
)

if column is None:
    raise ValueError(
        "No se encontró la columna contributors ni contribuidores."
    )

# Excluir la fila del diccionario de columnas
records = [
    row for row in records
    if not (
        (row.get("affinity_group") or "").strip() == "grupo_de_afinidad"
        and (row.get("entity_type") or "").strip() == "tipo_de_entidad"
        and (row.get("item") or "").strip() == "artículo"
    )
]

# Calcular registros
total = len(records)

capturados = sum(
    1 for row in records
    if (row.get(column) or "").strip()
)

pendientes = total - capturados

if total == 0:
    raise ValueError("No hay registros para analizar.")

porcentaje = (capturados / total) * 100

# Crear gráfica
fig, ax = plt.subplots(figsize=(9, 3.5))

ax.barh(
    ["Gráfica del progreso de captura"],
    [capturados],
    color="#16A36A",
    label="Capturados"
)

ax.barh(
    ["Gráfica del progreso de captura"],
    [pendientes],
    left=[capturados],
    color="#DCE2E8",
    label="Pendientes"
)

ax.set_xlim(0, total)
ax.set_xlabel("Número de registros")
ax.set_title(
    f"Progreso de captura de contribuidores: {porcentaje:.1f}%"
)

# Mostrar cantidad capturada
if capturados > 0:
    ax.text(
        capturados / 2,
        0,
        str(capturados),
        ha="center",
        va="center",
        color="white",
        fontweight="bold"
    )

# Mostrar cantidad pendiente
if pendientes > 0:
    ax.text(
        capturados + pendientes / 2,
        0,
        str(pendientes),
        ha="center",
        va="center",
        color="#333333",
        fontweight="bold"
    )

ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.25),
    ncol=2,
    frameon=False
)

fig.text(
    0.5,
    0.02,
    f"Capturados: {capturados} | "
    f"Pendientes: {pendientes} | Total: {total}",
    ha="center"
)

plt.tight_layout(rect=[0, 0.12, 1, 1])

plt.savefig(
    OUTPUT_FILE,
    dpi=160,
    bbox_inches="tight"
)

plt.close()

# Reportar resultados en GitHub Actions
print("===== PROGRESO DE CAPTURA =====")
print(f"Columna analizada: {column}")
print(f"Total de registros: {total}")
print(f"Capturados: {capturados}")
print(f"Pendientes: {pendientes}")
print(f"Porcentaje de captura: {porcentaje:.2f}%")
print(f"Gráfica generada: {OUTPUT_FILE}")

