from fpdf import FPDF
import os

class AnalyticsPDF(FPDF):
    def header(self):
        # Logo placeholder (optional)
        self.set_font('Helvetica', 'B', 20)
        self.set_text_color(41, 128, 185) # Blue
        self.cell(0, 20, 'AI SaaS Business Analytics Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(insights, summary, output_filename):
    pdf = AnalyticsPDF()
    pdf.add_page()
    
    # Summary Section
    pdf.set_font("Helvetica", 'B', 16)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "Performance Summary", 0, 1)
    pdf.set_draw_color(41, 128, 185)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)

    pdf.set_font("Helvetica", size=12)
    pdf.cell(95, 10, f"Total Revenue: ${summary['total_revenue']:,.2f}", 0, 0)
    pdf.cell(95, 10, f"Total Orders: {summary['total_orders']}", 0, 1)
    pdf.cell(95, 10, f"Avg Order Value: ${summary['avg_order_value']:,.2f}", 0, 0)
    pdf.cell(95, 10, f"Growth Rate: {summary['growth_rate']}%", 0, 1)
    pdf.cell(0, 10, f"Top Product: {summary['top_product']}", 0, 1)
    pdf.ln(10)

    # AI Insights Section
    pdf.set_font("Helvetica", 'B', 16)
    pdf.cell(0, 10, "AI-Powered Business Analysis", 0, 1)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)

    pdf.set_font("Helvetica", size=11)
    # Basic markdown to PDF cleanup
    clean_insights = insights.replace('### ', '').replace('**', '')
    pdf.multi_cell(0, 7, clean_insights)

    # Ensure uploads directory exists
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
        
    pdf_path = os.path.join('uploads', output_filename)
    pdf.output(pdf_path)
    return pdf_path
