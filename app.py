import io
import json
import os
from datetime import datetime

import pandas as pd
from flask import Flask, Response, render_template, request
from openpyxl.styles import Alignment, Border, Font, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback-secret-key-change-in-production')
app.config['ENV'] = os.getenv('FLASK_ENV', 'development')

def cargar_catalogo():
    """Carga el catálogo de productos desde productos.json"""
    try:
        with open('productos.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

CATALOGO_PRODUCTOS = cargar_catalogo()
PRECIOS_POR_PRODUCTO = {p['nombre']: p['precio'] for p in CATALOGO_PRODUCTOS}

def crear_archivo_excel(nombre_compania, items):
    """Genera archivo Excel con formato profesional"""
    monto_total = sum(item['Cantidad'] * item['Precio $'] for item in items)
    df_items = pd.DataFrame(items, columns=['Producto', 'Cantidad', 'Precio $'])
    output = io.BytesIO()

    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        sheet_name = 'Pedido'
        df_titulo = pd.DataFrame([f"Pedido para {nombre_compania}"])
        df_titulo.to_excel(writer, sheet_name=sheet_name, startrow=0, index=False, header=False)
        df_items.to_excel(writer, sheet_name=sheet_name, startrow=2, index=False)

        worksheet = writer.sheets[sheet_name]
        num_rows, num_cols = df_items.shape
        table_range = f"A3:{get_column_letter(num_cols)}{3 + num_rows}"
        tabla = Table(displayName="TablaPedido", ref=table_range)
        style = TableStyleInfo(
            name="TableStyleMedium9", showFirstColumn=False,
            showLastColumn=False, showRowStripes=True, showColumnStripes=False
        )
        tabla.tableStyleInfo = style
        worksheet.add_table(tabla)

        fila_total_idx = worksheet.max_row + 2
        font_bold = Font(bold=True)
        alineacion_derecha = Alignment(horizontal='right')
        borde_superior = Border(top=Side(style='thin'))

        celda_etiqueta_total = worksheet[f"B{fila_total_idx}"]
        celda_etiqueta_total.value = "Monto Total:"
        celda_etiqueta_total.font = font_bold
        celda_etiqueta_total.alignment = alineacion_derecha
        celda_etiqueta_total.border = borde_superior

        celda_valor_total = worksheet[f"C{fila_total_idx}"]
        celda_valor_total.value = monto_total
        celda_valor_total.number_format = '"$"#,##0.00'
        celda_valor_total.font = font_bold
        celda_valor_total.border = borde_superior

        worksheet.column_dimensions['A'].width = 35
        worksheet.column_dimensions['B'].width = 15
        worksheet.column_dimensions['C'].width = 15

    output.seek(0)
    return output

@app.route('/')
def index():
    return render_template('index.html', productos=CATALOGO_PRODUCTOS)

@app.route('/generar_excel', methods=['POST'])
def generar_excel():
    """Genera y descarga archivo Excel del pedido"""
    nombre_compania = request.form.get('nombre_compania')
    nombres_producto = request.form.getlist('producto[]')
    cantidades = request.form.getlist('cantidad[]')

    items_del_pedido = []
    for nombre, cantidad in zip(nombres_producto, cantidades):
        if nombre in PRECIOS_POR_PRODUCTO:
            items_del_pedido.append({
                'Producto': nombre,
                'Cantidad': int(cantidad),
                'Precio $': PRECIOS_POR_PRODUCTO[nombre]
            })

    buffer = crear_archivo_excel(nombre_compania, items_del_pedido)
    nombre_archivo = (
        f"Pedido_{nombre_compania.replace(' ', '_')}_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    )

    return Response(
        buffer,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment;filename={nombre_archivo}"}
    )

if __name__ == '__main__':
    host = os.getenv('HOST', '127.0.0.1')
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(host=host, port=port, debug=debug)