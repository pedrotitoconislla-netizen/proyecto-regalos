from django.contrib import admin
from django.http import FileResponse
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from .models import RegistroNino

# --- Función para generar el PDF ---
def descargar_pdf(modeladmin, request, queryset):
    # 1. Crear un buffer (memoria temporal)
    buffer = io.BytesIO()
    
    # 2. Crear el objeto Canvas de ReportLab
    p = canvas.Canvas(buffer, pagesize=letter)
    
    # 3. Dibujar el encabezado
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 750, "Lista de Niños Registrados para Regalos")
    
    p.setFont("Helvetica", 12)
    p.drawString(100, 730, "-------------------------------------------------------------------")
    
    # 4. Iterar sobre los niños seleccionados y escribirlos
    y = 700 # Altura inicial
    for nino in queryset:
        texto = f"- {nino.nombre_nino} ({nino.edad} años) | Apoderado: {nino.nombre_apoderado}"
        p.drawString(100, y, texto)
        y -= 20 # Bajar 20 puntos para la siguiente línea
        
        # Si llegamos al final de la hoja, crear nueva página
        if y < 50:
            p.showPage()
            y = 750
            
    # 5. Cerrar el PDF y devolverlo al navegador
    p.showPage()
    p.save()
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename='lista_regalos.pdf')

# Le damos un nombre bonito a la acción en el panel
descargar_pdf.short_description = "Descargar lista en PDF"


# --- Configuración del Admin ---
@admin.register(RegistroNino)
class RegistroNinoAdmin(admin.ModelAdmin):
    list_display = ('nombre_nino', 'edad', 'genero', 'nombre_apoderado', 'fecha_registro')
    list_filter = ('genero', 'edad')
    search_fields = ('nombre_nino', 'nombre_apoderado')
    
    # Aquí conectamos la función del PDF al admin
    actions = [descargar_pdf]