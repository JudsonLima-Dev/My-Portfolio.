from fpdf import FPDF
from cases import CASES
import os

# VA Pro Design System Colors (Converted from HSL in project_documentation.md)
COLOR_PRIMARY = (16, 28, 46)      # hsl(220, 65%, 18%) - Deep Navy
COLOR_SECONDARY = (41, 128, 119)   # hsl(175, 60%, 40%) - Teal Accent
COLOR_BEFORE_BG = (253, 231, 231)  # hsl(0, 72%, 95%) - Red Light
COLOR_BEFORE_TEXT = (234, 30, 30)  # hsl(0, 72%, 51%) - Red Accent
COLOR_AFTER_BG = (230, 249, 239)   # hsl(152, 60%, 94%) - Green Light
COLOR_AFTER_TEXT = (43, 184, 113)  # hsl(152, 60%, 42%) - Green Accent
COLOR_WHITE_ICE = (248, 250, 252)  # #F8FAFC
COLOR_TEXT_DARK = (30, 41, 59)     # Slate Dark

class PortfolioPDF(FPDF):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_auto_page_break(auto=True, margin=15)
        self.set_font("Helvetica", size=12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"VA Portfolio Case Study | Judson Lima | Page {self.page_no()}", align="C")

    def draw_hero(self, service_name, subtitle, client_name):
        # Background for Hero (Landing Page Header)
        self.set_fill_color(*COLOR_PRIMARY)
        self.rect(0, 0, 210, 80, "F")
        
        # Hero Content
        self.set_xy(15, 20)
        self.set_font("Helvetica", "B", 26)
        self.set_text_color(255, 255, 255)
        self.cell(0, 15, f"SERVICE: {service_name.upper()}", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("Helvetica", "", 14)
        self.set_text_color(226, 232, 240)
        self.cell(0, 10, subtitle, new_x="LMARGIN", new_y="NEXT")
        
        self.ln(2)
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(*COLOR_SECONDARY)
        self.cell(0, 8, f"CLIENT: {client_name.upper()}", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(200, 200, 200)
        self.cell(0, 6, "PREPARED BY JUDSON LIMA", new_x="LMARGIN", new_y="NEXT")

    def draw_section_header(self, title, color=None):
        if color is None:
            color = COLOR_PRIMARY
        self.ln(10)
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(*color)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        # Decorative underline block
        curr_y = self.get_y()
        self.set_fill_color(*COLOR_SECONDARY)
        self.rect(15, curr_y, 30, 1.5, "F")
        self.ln(6)

    def draw_card(self, title, content, color_bg, title_color=None):
        if title_color is None:
            title_color = COLOR_PRIMARY
            
        x_start = 15
        width = 180
        padding = 8
        
        # Calculate height needed
        self.set_font("Helvetica", "", 10.5)
        lines = self.multi_cell(width - (padding * 2), 6, content, dry_run=True, output="LINES")
        height = (len(lines) * 6) + 24 # padding + title space
        
        # Draw Card
        self.set_fill_color(*color_bg)
        self.set_draw_color(203, 213, 225) # Slate-300
        self.set_line_width(0.1)
        self.rect(x_start, self.get_y(), width, height, style="FD", round_corners=True, corner_radius=4)
        
        # Card Title
        self.set_xy(x_start + padding, self.get_y() + padding)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*title_color)
        self.cell(0, 6, title, new_x="LMARGIN", new_y="NEXT")
        
        # Card Content
        self.set_x(x_start + padding)
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(*COLOR_TEXT_DARK)
        self.multi_cell(width - (padding * 2), 6, content)
        
        self.set_y(self.get_y() + 8)

    def draw_bullet_list(self, items):
        for item in items:
            self.set_x(20)
            self.set_fill_color(*COLOR_SECONDARY)
            curr_y = self.get_y() + 2.5
            self.circle(22, curr_y, 0.8, style="F")
            
            self.set_xy(26, self.get_y())
            self.set_font("Helvetica", "", 11)
            self.set_text_color(*COLOR_TEXT_DARK)
            # Handle item with bold prefix if colon exists
            if ":" in item:
                prefix, rest = item.split(":", 1)
                self.set_font("Helvetica", "B", 11)
                self.write(7, prefix + ":")
                self.set_font("Helvetica", "", 11)
                self.multi_cell(0, 7, rest)
            else:
                self.multi_cell(0, 7, item)
        self.ln(2)

def generate_pdf(case, output_dir):
    pdf = PortfolioPDF()
    pdf.add_page()
    
    # Background for the whole page (White Ice)
    pdf.set_fill_color(*COLOR_WHITE_ICE)
    pdf.rect(0, 80, 210, 217, "F")
    
    # 1. HERO SECTION
    pdf.draw_hero(case['service_name'], case['hero_subtitle'], case['client_name'])
    
    pdf.set_y(90)
    
    # 2. PROBLEM (Pain Point)
    pdf.draw_section_header("1. THE CHALLENGE")
    pdf.set_font("Helvetica", "", 11.5)
    pdf.set_text_color(*COLOR_TEXT_DARK)
    pdf.multi_cell(0, 7, case['problem'])
    
    # 3. SCENARIO (Simulação)
    pdf.draw_section_header("2. PROJECT SCENARIO")
    pdf.set_font("Helvetica", "I", 11)
    pdf.set_text_color(*COLOR_TEXT_DARK)
    pdf.multi_cell(0, 6, case['scenario'])
    
    # 4. BEFORE & 5. AFTER (Visual Transformation)
    pdf.ln(4)
    pdf.draw_card("BEFORE: THE MESSY STATE", case['before'], COLOR_BEFORE_BG, title_color=COLOR_BEFORE_TEXT)
    pdf.draw_card("AFTER: THE PROFESSIONAL SOLUTION", case['after'], COLOR_AFTER_BG, title_color=COLOR_AFTER_TEXT)
    
    # 6. PROCESS (What was done)
    pdf.draw_section_header("3. EXECUTION STEPS")
    pdf.draw_bullet_list(case['process'])
    
    # 7. BENEFITS (Quantified Results)
    pdf.draw_section_header("4. MEASURABLE BENEFITS")
    pdf.draw_bullet_list(case['benefits'])
    
    # 8. CONCLUSION
    pdf.draw_section_header("5. FINAL OUTCOME")
    pdf.set_fill_color(230, 242, 255) # Match light blue from docs
    pdf.rect(15, pdf.get_y(), 180, 25, "F", round_corners=True, corner_radius=3)
    pdf.set_xy(20, pdf.get_y() + 5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*COLOR_PRIMARY)
    pdf.multi_cell(170, 7, case['conclusion'], align="C")
    
    # Save the PDF
    filename = f"Portfolio_Case_{case['id']}.pdf"
    filepath = os.path.join(output_dir, filename)
    pdf.output(filepath)
    print(f"Generated: {filepath}")

if __name__ == "__main__":
    output_folder = "output"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    print(f"--- Starting Portfolio Generation ---")
    for case in CASES:
        generate_pdf(case, output_folder)
    print(f"--- Finished! Check the '{output_folder}' directory ---")
