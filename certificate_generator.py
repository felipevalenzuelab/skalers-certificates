"""
Generador de Certificados PDF Moderno FINAL para Skalers
Diseño elegante con degradado negro a morado
Firma dibujada como texto manuscrito elegante
"""

from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
from PIL import Image
import os
from pathlib import Path

class FinalCertificateGenerator:
    def __init__(self, output_dir="certificates"):
        """Inicializa el generador de certificados"""
        self.output_dir = output_dir
        Path(self.output_dir).mkdir(exist_ok=True)
        self.logo_path = "logo.png"
        
        # Registrar fuente cursiva si está disponible
        try:
            pdfmetrics.registerFont(TTFont('Serif-Italic', 
                '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'))
            self.has_serif_italic = True
        except:
            self.has_serif_italic = False
        
    def create_gradient_background(self, width, height, output_path="gradient_bg.png"):
        """Crea un fondo con degradado negro a morado suave"""
        img = Image.new('RGB', (width, height), color='black')
        pixels = img.load()
        
        # Degradado: Negro (#0a0014) a Morado (#5a189a)
        for y in range(height):
            ratio = y / height
            r = int(10 + (90 * ratio))
            g = int(0 + (24 * ratio))
            b = int(20 + (154 * ratio))
            
            for x in range(width):
                pixels[x, y] = (r, g, b)
        
        img.save(output_path)
        return output_path
    
    def draw_signature(self, c, x, y, name="Francisco Javier Valenzuela Barriga"):
        """Dibuja una firma elegante como texto manuscrito"""
        # Usar una fuente cursiva elegante
        if self.has_serif_italic:
            c.setFont("Serif-Italic", 24)
        else:
            c.setFont("Helvetica-Oblique", 24)
        
        c.setFillColor(HexColor("#FFFFFF"))  # Blanco
        
        # Dibujar la firma con estilo
        # Abreviar el nombre para que se vea como una firma
        firma_text = "F.J.V.B."
        c.drawString(x, y, firma_text)
        
        # Agregar un pequeño trazo decorativo bajo la firma
        c.setLineWidth(1.5)
        c.setStrokeColor(HexColor("#7B2CBF"))
        c.line(x - 0.1*inch, y - 0.15*inch, x + 1.2*inch, y - 0.15*inch)
    
    def generate_certificate(self, student_name, completion_date, certificate_number, 
                           course_duration_days=None, output_filename=None):
        """Genera un certificado PDF con diseño moderno elegante"""
        
        if isinstance(completion_date, str):
            completion_date = datetime.strptime(completion_date, "%Y-%m-%d")
        
        if not output_filename:
            safe_name = student_name.replace(" ", "_").lower()
            timestamp = completion_date.strftime("%Y%m%d")
            output_filename = f"Certificado_{safe_name}_{timestamp}.pdf"
        
        output_path = os.path.join(self.output_dir, output_filename)
        
        pdf_width, pdf_height = landscape(letter)
        
        # Crear fondo degradado
        gradient_path = "temp_gradient.png"
        self.create_gradient_background(
            int(pdf_width * 72 / 72),
            int(pdf_height * 72 / 72),
            gradient_path
        )
        
        c = canvas.Canvas(output_path, pagesize=landscape(letter))
        
        # Dibujar fondo degradado
        try:
            gradient = ImageReader(gradient_path)
            c.drawImage(gradient, 0, 0, width=pdf_width, height=pdf_height)
        except:
            c.setFillColor(HexColor("#0a0014"))
            c.rect(0, 0, pdf_width, pdf_height, fill=1, stroke=0)
        
        # ===== BORDES =====
        c.setLineWidth(4)
        c.setStrokeColor(HexColor("#7B2CBF"))
        c.rect(0.35*inch, 0.35*inch, pdf_width - 0.7*inch, pdf_height - 0.7*inch)
        
        c.setLineWidth(1)
        c.setStrokeColor(HexColor("#B565FF"))
        c.rect(0.5*inch, 0.5*inch, pdf_width - 1*inch, pdf_height - 1*inch)
        
        # ===== LOGO SKALERS =====
        try:
            logo = ImageReader(self.logo_path)
            logo_width = 1.3 * inch
            logo_x = (pdf_width - logo_width) / 2
            c.drawImage(logo, logo_x, pdf_height - 1.6*inch, 
                       width=logo_width, height=0.85*inch, 
                       preserveAspectRatio=True)
        except Exception as e:
            print(f"Advertencia: Logo no cargado: {e}")
        
        # ===== TÍTULO =====
        c.setFont("Helvetica-Bold", 60)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawCentredString(pdf_width/2, pdf_height - 2.4*inch, "CERTIFICADO")
        
        # ===== SUBTÍTULO =====
        c.setFont("Helvetica-Bold", 32)
        c.setFillColor(HexColor("#B565FF"))
        c.drawCentredString(pdf_width/2, pdf_height - 3*inch, "Affiliate Mastery")
        
        # ===== LÍNEA DECORATIVA =====
        c.setLineWidth(2.5)
        c.setStrokeColor(HexColor("#7B2CBF"))
        c.line(1.5*inch, pdf_height - 3.25*inch, pdf_width - 1.5*inch, pdf_height - 3.25*inch)
        
        # ===== TEXTO DE OTORGAMIENTO =====
        c.setFont("Helvetica", 14)
        c.setFillColor(HexColor("#D8B3FF"))
        c.drawCentredString(pdf_width/2, pdf_height - 3.7*inch, "Se otorga este certificado a:")
        
        # ===== NOMBRE DEL ESTUDIANTE =====
        c.setFont("Helvetica-Bold", 42)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawCentredString(pdf_width/2, pdf_height - 4.45*inch, student_name.upper())
        
        # ===== LÍNEA BAJO EL NOMBRE =====
        c.setLineWidth(1.5)
        c.setStrokeColor(HexColor("#B565FF"))
        c.line(1.2*inch, pdf_height - 4.7*inch, pdf_width - 1.2*inch, pdf_height - 4.7*inch)
        
        # ===== DESCRIPCIÓN =====
        c.setFont("Helvetica", 12)
        c.setFillColor(HexColor("#D8B3FF"))
        
        descripcion = "Por haber completado exitosamente el curso de Affiliate Mastery"
        if course_duration_days:
            descripcion += f" con una duración de {course_duration_days} días"
        descripcion += " de Skalers."
        
        y_pos = pdf_height - 5.25*inch
        max_width = pdf_width - 2.2*inch
        words = descripcion.split()
        line = ""
        for word in words:
            test_line = line + word + " "
            if c.stringWidth(test_line, "Helvetica", 12) < max_width:
                line = test_line
            else:
                c.drawCentredString(pdf_width/2, y_pos, line)
                y_pos -= 0.3*inch
                line = word + " "
        if line:
            c.drawCentredString(pdf_width/2, y_pos, line)
        
        # ===== FECHA =====
        c.setFont("Helvetica", 11)
        c.setFillColor(HexColor("#B565FF"))
        fecha_texto = f"Fecha de finalización: {completion_date.strftime('%d de %B de %Y').replace('January', 'Enero').replace('February', 'Febrero').replace('March', 'Marzo').replace('April', 'Abril').replace('May', 'Mayo').replace('June', 'Junio').replace('July', 'Julio').replace('August', 'Agosto').replace('September', 'Septiembre').replace('October', 'Octubre').replace('November', 'Noviembre').replace('December', 'Diciembre')}"
        c.drawCentredString(pdf_width/2, pdf_height - 6.5*inch, fecha_texto)
        
        # ===== SECCIÓN FIRMA (IZQUIERDA) =====
        firma_x = 1.3 * inch
        firma_y_base = 1.0 * inch
        
        # Línea para firma
        c.setLineWidth(1.5)
        c.setStrokeColor(HexColor("#7B2CBF"))
        c.line(firma_x, firma_y_base + 0.35*inch, firma_x + 1.8*inch, firma_y_base + 0.35*inch)
        
        # Dibujar firma manuscrita
        self.draw_signature(c, firma_x + 0.1*inch, firma_y_base + 0.5*inch)
        
        # Nombre bajo firma
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawString(firma_x, firma_y_base - 0.15*inch, "Francisco Javier Valenzuela Barriga")
        
        # Título bajo firma
        c.setFont("Helvetica", 10)
        c.setFillColor(HexColor("#B565FF"))
        c.drawString(firma_x, firma_y_base - 0.4*inch, "Fundador de Skalers")
        
        # ===== NÚMERO DE CERTIFICADO (DERECHA) =====
        cert_x = pdf_width - 2.8 * inch
        
        c.setFont("Helvetica", 10)
        c.setFillColor(HexColor("#B565FF"))
        c.drawString(cert_x, firma_y_base + 0.3*inch, "Certificado #")
        
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(HexColor("#FFFFFF"))
        c.drawString(cert_x, firma_y_base - 0.05*inch, certificate_number)
        
        # Línea decorativa bajo número
        c.setLineWidth(1)
        c.setStrokeColor(HexColor("#7B2CBF"))
        c.line(cert_x, firma_y_base - 0.3*inch, cert_x + 1.8*inch, firma_y_base - 0.3*inch)
        
        # Guardar PDF
        c.save()
        
        # Limpiar
        try:
            os.remove(gradient_path)
        except:
            pass
        
        return output_path


def generate_certificate_from_whop_data(whop_data):
    """Genera un certificado a partir de datos de Whop"""
    generator = FinalCertificateGenerator()
    return generator.generate_certificate(
        student_name=whop_data['student_name'],
        completion_date=whop_data['completion_date'],
        certificate_number=whop_data['certificate_number'],
        course_duration_days=whop_data.get('course_duration_days'),
    )


if __name__ == "__main__":
    generator = FinalCertificateGenerator()
    
    cert_path = generator.generate_certificate(
        student_name="Juan Pérez García",
        completion_date=datetime.now(),
        certificate_number="CERT-2024-001",
        course_duration_days=30
    )
    
    print(f"✅ Certificado generado: {cert_path}")
