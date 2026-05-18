# Create an Excel project plan using openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from datetime import date, timedelta

wb = Workbook()
ws = wb.active
ws.title = "Plan Implementación"

# Headers
headers = ["Fase", "Actividad", "Responsable", "Inicio", "Fin", "Duración (días)", "Estado"]
ws.append(headers)

# Bold headers
for col in range(1, len(headers)+1):
    ws.cell(row=1, column=col).font = Font(bold=True)
    ws.cell(row=1, column=col).alignment = Alignment(horizontal="center")

# Helper to add rows
def add_row(fase, actividad, responsable, start, duration):
    end = start + timedelta(days=duration-1)
    ws.append([fase, actividad, responsable, start, end, duration, "Pendiente"])

# Start date
start_date = date(2026, 5, 11)

# Phase 0
add_row("Fase 0", "Solicitar workspace ID OXXO", "Toka/OXXO", start_date, 2)
add_row("Fase 0", "Crear recipient y permisos", "Data Eng", start_date+timedelta(days=2), 2)
add_row("Fase 0", "Montar catálogo y validar", "Data Eng/OXXO", start_date+timedelta(days=4), 2)

# Phase 1
add_row("Fase 1", "Implementar vistas dinámicas", "Data Eng", start_date+timedelta(days=7), 4)
add_row("Fase 1", "Definir particionamiento", "Data Eng", start_date+timedelta(days=11), 3)
add_row("Fase 1", "Definir data contract", "Arquitecto", start_date+timedelta(days=14), 3)

# Phase 2
add_row("Fase 2", "Definir onboarding", "Arquitecto", start_date+timedelta(days=17), 3)
add_row("Fase 2", "Configurar Open Sharing", "Data Eng", start_date+timedelta(days=20), 4)
add_row("Fase 2", "Automatización scripts", "Data Eng", start_date+timedelta(days=24), 4)

# Phase 3
add_row("Fase 3", "Análisis de costos", "FinOps", start_date+timedelta(days=28), 3)
add_row("Fase 3", "Definir lineamientos", "Arquitecto", start_date+timedelta(days=31), 2)

# Phase 4
add_row("Fase 4", "Gestión de cambios", "Arquitecto", start_date+timedelta(days=33), 3)
add_row("Fase 4", "Monitoreo", "Data Eng", start_date+timedelta(days=36), 3)
add_row("Fase 4", "Automatizar retención", "Data Eng", start_date+timedelta(days=39), 2)

# Adjust column widths
widths = [12, 35, 20, 12, 12, 18, 12]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[chr(64+i)].width = w

# Save file
file_path = "plan_implementacion_delta_sharing.xlsx"
wb.save(file_path)

file_path