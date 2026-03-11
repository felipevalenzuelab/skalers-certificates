"""
Generador de Certificados PDF Moderno para Skalers
Diseño elegante con degradado negro a morado
"""

from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from datetime import datetime
from PIL import Image, ImageDraw, ImageFilter
import os
from pathlib import Path

class ModernCertificateGenerator:
    def __init__(self, output_dir="certificates"):
        """Inicializa el generador de certificados moderno"""
        self.output_dir = output_dir
        Path(self.output_dir).mkdir(exist_ok=True)
        
        # Rutas de activos
        self.logo_path = "logo.png"
        self.firma_path = "firma_limpia.png"
        
    def create_gradient_background(self, width, height, output_path="gradient_bg.png"):
        """Crea un fondo con degradado negro a morado"""
        # Crear imagen
        img = Image.new('RGB', (width, height), color='black')
        pixels = img.load()
        
        # Colores: Negro (#000000) a Morado (#7B2CBF)
        for y in range(height):
            # Interpolación de color
            ratio = y / height
            
            # Degradado de negro a morado
            r = int(0 + (123 * ratio))  # 0 a 123
            g = int(0 + (44 * ratio))   # 0 a 44
            b = int(0 + (191 * ratio))  # 0 a 191
            
            for x in range(width):
                pixels[x, y] = (r, g, b)
        
        img.save(output_path)
        return output_path
    
    def generate_certificate(self, student_name, completion_date, certificate_number, 
                           course_duration_days=None, output_filename=None):
        """
        Genera un certificado PDF con diseño moderno
        
        Args:
            student_name: Nombre del estudiante
            completion_date: Fecha de finalización
            certificate_number: Número único del certificado
            course_duration_days: Duración del curso en días
            output_filename: Nombre del archivo de salida
        """
        
        # Convertir fecha si es string
        if isinstance(completion_date, str):
            completion_date = datetime.strptime(completion_date, "%Y-%m-%d")
        
        # Generar nombre de archivo
        if not output_filename:
            safe_name = student_name.replace(" ", "_").lower()
            timestamp = completion_date.strftime("%Y%m%d")
            output_filename = f"Certificado_{safe_name}_{timestamp}.pdf"
        
        output_path = os.path.join(self.output_dir, output_filename)
        
        # Dimensiones
        pdf_width, pdf_height = landscape(letter)
        
        # Crear fondo degradado
        gradient_path = "temp_gradient.png"
        self.create_gradient_background(
            int(pdf_width * 72 / 72),  # convertir a píxeles
            int(pdf_height * 72 / 72),
            gradient_path
        )
        
        # Crear canvas
        c = canvas.Canvas(output_path, pagesize=landscape(letter))
        
        # Dibujar fondo degradado
        try:
            gradient = ImageReader(gradient_path)
            c.drawImage(gradient, 0, 0, width=pdf_width, height=pdf_height)
        except:
            # Si falla, usar fondo sólido
            c.setFillColor(HexColor("#1a0033"))
            c.rect(0, 0, pdf_width, pdf_height, fill=1, stroke=0)
        
        # Borde decorativo (línea dorada/morada)
        c.setLineWidth(3)
        c.setStrokeColor(HexColor("#9D4EDD"))  # Morado claro
        c.rect(0.4*inch, 0.4*inch, pdf_width - 0.8*inch, pdf_height - 0.8*inch)
        
        # Borde interior más delgado
        c.setLineWidth(1)
        c.setStrokeColor(HexColor("#C77DFF"))  # Morado más claro
        c.rect(0.5*inch, 0.5*inch, pdf_width - 1*inch, pdf_height - 1*inch)
        
        # ===== LOGO SKALERS (Arriba) =====
        try:
            logo = ImageReader(self.logo_path)
            # Posicionar logo arriba al centro
            logo_width = 1.2 * inch
            logo_x = (pdf_width - logo_width) / 2
            c.drawImage(logo, logo_x, pdf_height - 1.5*inch, 
                       width=logo_width, height=0.8*inch, 
                       preserveAspectRatio=True)
        except Exception as e:
            print(f"Advertencia: No se pudo cargar el logo: {e}")
        
        # ===== TÍTULO PRINCIPAL =====
        c.setFont("Helvetica-Bold", 56)
        c.setFillColor(HexColor("#FFFFFF"))  # Blanco
        c.drawCentredString(pdf_width/2, pdf_height - 2.3*inch, "CERTIFICADO")
        
        # ===== SUBTÍTULO =====
        c.setFont("Helvetica-Bold", 28)
        c.setFillColor(HexColor("#C77DFF"))  # Morado claro
        c.drawCentredString(pdf_width/2, pdf_height - 2.9*inch, "Affiliate Mastery")
        
        # ===== LÍNEA DECORATIVA =====
        c.setLineWidth(2)
        c.setStrokeColor(HexColor("#9D4EDD"))  # Morado
        c.line(1.8*inch, pdf_height - 3.15*inch, pdf_width - 1.8*inch, pdf_height - 3.15*inch)
        
        # ===== TEXTO DE OTORGAMIENTO =====
        c.setFont("Helvetica", 14)
        c.setFillColor(HexColor("#E0AAFF"))  # Morado muy claro
        c.drawCentredString(pdf_width/2, pdf_height - 3.6*inch, "Se otorga este certificado a:")
        
        # ===== NOMBRE DEL ESTUDIANTE =====
        c.setFont("Helvetica-Bold", 38)
        c.setFillColor(HexColor("#FFFFFF"))  # Blanco
        c.drawCentredString(pdf_width/2, pdf_height - 4.3*inch, student_name.upper())
        
        # ===== LÍNEA BAJO EL NOMBRE =====
        c.setLineWidth(1.5)
        c.setStrokeColor(HexColor("#C77DFF"))
        c.line(1.5*inch, pdf_height - 4.5*inch, pdf_width - 1.5*inch, pdf_height - 4.5*inch)
        
        # ===== DESCRIPCIÓN =====
        c.setFont("Helvetica", 13)
        c.setFillColor(HexColor("#E0AAFF"))
        
        descripcion = "Por haber completado exitosamente el curso de Affiliate Mastery"
        if course_duration_days:
            descripcion += f" con una duración de {course_duration_days} días"
        descripcion += " de Skalers."
        
        # Envolver texto
        y_pos = pdf_height - 5.1*inch
        max_width = pdf_width - 2*inch
        words = descripcion.split()
        line = ""
        for word in words:
            test_line = line + word + " "
            if c.stringWidth(test_line, "Helvetica", 13) < max_width:
                line = test_line
            else:
                c.drawCentredString(pdf_width/2, y_pos, line)
                y_pos -= 0.35*inch
                line = word + " "
        if line:
            c.drawCentredString(pdf_width/2, y_pos, line)
        
        # ===== FECHA =====
        c.setFont("Helvetica", 12)
        c.setFillColor(HexColor("#C77DFF"))
        fecha_texto = f"Fecha de finalización: {completion_date.strftime('%d de %B de %Y').replace('January', 'Enero').replace('February', 'Febrero').replace('March', 'Marzo').replace('April', 'Abril').replace('May', 'Mayo').replace('June', 'Junio').replace('July', 'Julio').replace('August', 'Agosto').replace('September', 'Septiembre').replace('October', 'Octubre').replace('November', 'Noviembre').replace('December', 'Diciembre')}"
        c.drawCentredString(pdf_width/2, pdf_height - 6.3*inch, fecha_texto)
        
        # ===== SECCIÓN FIRMA (IZQUIERDA) =====
        firma_x = 1.2 * inch
        firma_y_base = 1.2 * inch
        
        # Dibujar línea para firma
        c.setLineWidth(1.5)
        c.setStrokeColor(HexColor("#9D4EDD"))
        c.line(firma_x, firma_y_base + 0.3*inch, firma_x + 1.8*inch, firma_y_base + 0.3*inch)
        
        # Insertar firma limpia
        try:
            firma = ImageReader(self.firma_path)
            c.drawImage(firma, firma_x - 0.2*inch, firma_y_base + 0.5*inch, 
                       width=2.2*inch, height=1*inch, 
                       preserveAspectRatio=True)
        except Exception as e:
            print(f"Advertencia: No se pudo cargar la firma: {e}")
        
        # Nombre bajo firma
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawString(firma_x, firma_y_base - 0.1*inch, "Francisco Javier Valenzuela Barriga")
        
        # Título bajo firma
        c.setFont("Helvetica", 10)
        c.setFillColor(HexColor("#C77DFF"))
        c.drawString(firma_x, firma_y_base - 0.35*inch, "Fundador de Skalers")
        
        # ===== NÚMERO DE CERTIFICADO (DERECHA) =====
        cert_x = pdf_width - 2.5 * inch
        
        c.setFont("Helvetica", 10)
        c.setFillColor(HexColor("#C77DFF"))
        c.drawString(cert_x, firma_y_base + 0.15*inch, f"Certificado #")
        
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawString(cert_x, firma_y_base - 0.15*inch, certificate_number)
        
        # Línea decorativa bajo número
        c.setLineWidth(1)
        c.setStrokeColor(HexColor("#9D4EDD"))
        c.line(cert_x, firma_y_base - 0.35*inch, cert_x + 1.8*inch, firma_y_base - 0.35*inch)
        
        # Guardar PDF
        c.save()
        
        # Limpiar archivo temporal
        try:
            os.remove(gradient_path)
        except:
            pass
        
        return output_path


def generate_certificate_from_whop_data(whop_data):
    """Genera un certificado a partir de datos de Whop"""
    generator = ModernCertificateGenerator()
    return generator.generate_certificate(
        student_name=whop_data['student_name'],
        completion_date=whop_data['completion_date'],
        certificate_number=whop_data['certificate_number'],
        course_duration_days=whop_data.get('course_duration_days'),
    )


if __name__ == "__main__":
    # Ejemplo de uso
    generator = ModernCertificateGenerator()
    
    # Generar certificado de prueba
    cert_path = generator.generate_certificate(
        student_name="Juan Pérez García",
        completion_date=datetime.now(),
        certificate_number="CERT-2024-001",
        course_duration_days=30
    )
    
    print(f"✅ Certificado generado: {cert_path}")
