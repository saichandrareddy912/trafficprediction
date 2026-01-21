import json
from fpdf import FPDF
from pptx import Presentation

# Paths
PDF_PATH = "HEMANTHFINALDOC.pdf"
LAYOUT_JSON = "HEMANTHFINALDOC_layout.json"
OUTPUT_PDF = "PROJECT_REPORT_FINAL.pdf"
OUTPUT_PPTX = "PROJECT_PRESENTATION.pptx"

# Load layout metadata (use first page size for all pages)
with open(LAYOUT_JSON, "r", encoding="utf-8") as f:
    layout = json.load(f)
first_page = layout[0]
PAGE_WIDTH = first_page["width"]
PAGE_HEIGHT = first_page["height"]

# Helper to clean any non‑ASCII characters
def clean_text(text: str) -> str:
    replacements = {
        "\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'",
        "\u2013": '-', "\u2014": '-', "\u2026": '...', "\u00a0": ' ', "\u2022": '-', "\u2028": ' '
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    # Remove any remaining non‑ASCII characters
    return text.encode('ascii', 'ignore').decode('ascii')

class ReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='pt', format=(PAGE_WIDTH, PAGE_HEIGHT))
        self.set_auto_page_break(auto=False, margin=0)
        self.set_font('Helvetica', '', 12)

    def footer(self):
        self.set_y(-30)
        self.set_font('Helvetica', 'I', 10)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, 'C')

    def add_title_page(self):
        self.add_page()
        self.set_font('Helvetica', 'B', 24)
        self.ln(120)
        self.cell(0, 30, clean_text("A Summer Industry Internship - I Report on"), 0, 1, 'C')
        self.set_font('Helvetica', 'B', 28)
        self.cell(0, 30, clean_text('"Traffic Volume Prediction Model"'), 0, 1, 'C')
        self.ln(20)
        self.set_font('Helvetica', '', 14)
        self.cell(0, 20, clean_text('During I B Tech CSE-AIML I Semester, in the year 2025'), 0, 1, 'C')
        self.cell(0, 20, clean_text('Submitted in partial fulfillment of the academic requirement'), 0, 1, 'C')
        self.cell(0, 20, clean_text('for the award of degree of'), 0, 1, 'C')
        self.ln(20)
        self.set_font('Helvetica', 'B', 18)
        self.cell(0, 20, clean_text('BACHELOR OF TECHNOLOGY'), 0, 1, 'C')
        self.set_font('Helvetica', '', 14)
        self.cell(0, 20, clean_text('in'), 0, 1, 'C')
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 20, clean_text('CSE - ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', 'B', 20)
        self.cell(0, 20, clean_text('SAI CHANDRA'), 0, 1, 'C')
        self.cell(0, 20, clean_text('(23311A6664)'), 0, 1, 'C')
        self.ln(15)
        self.set_font('Helvetica', '', 14)
        self.cell(0, 20, clean_text('Under the Guidance of'), 0, 1, 'C')
        self.set_font('Helvetica', 'B', 14)
        self.cell(0, 20, clean_text('Mrs. G. Anusha'), 0, 1, 'C')
        self.set_font('Helvetica', '', 12)
        self.cell(0, 15, clean_text('Assistant Professor'), 0, 1, 'C')
        self.cell(0, 15, clean_text('Department of CSE-AIML'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 20, clean_text('SREENIDHI INSTITUTE OF SCIENCE AND TECHNOLOGY'), 0, 1, 'C')
        self.set_font('Helvetica', '', 12)
        self.cell(0, 15, clean_text('(An Autonomous Institution)'), 0, 1, 'C')
        self.cell(0, 15, clean_text('Ghatkesar, R.R. District, Hyderabad - 501301'), 0, 1, 'C')

    def add_certificate(self):
        self.add_page()
        self.set_font('Helvetica', 'B', 22)
        self.ln(80)
        self.cell(0, 20, clean_text('BONAFIDE CERTIFICATE'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', '', 14)
        cert_text = (
            "This is to certify that Mr. SAI CHANDRA (23311A6664), student of I B.Tech "
            "CSE-AIML I Semester, has successfully completed Summer Industry Internship - I on \"Traffic Volume Prediction Model\" "
            "in partial fulfillment of the academic requirement of the Jawaharlal Nehru Technological University Hyderabad "
            "during the year 2025 and that to the best of my knowledge the report has not been submitted to any other institute or university for the award of any degree."
        )
        self.multi_cell(0, 18, clean_text(cert_text), align='J')
        self.ln(30)
        self.set_font('Helvetica', 'B', 14)
        self.cell(90, 20, clean_text('Internship Coordinator:'), 0, 0, 'L')
        self.cell(90, 20, clean_text('Head of the Department:'), 0, 1, 'L')
        self.ln(20)
        self.set_font('Helvetica', 'B', 14)
        self.cell(90, 20, clean_text('Mrs. G. Anusha'), 0, 0, 'L')
        self.cell(90, 20, clean_text('Dr. T. Venkat Narayana Rao'), 0, 1, 'L')
        self.set_font('Helvetica', '', 12)
        self.cell(90, 15, clean_text('Assistant Professor'), 0, 0, 'L')
        self.cell(90, 15, clean_text('Department of CSE-AIML'), 0, 1, 'L')
        self.ln(20)
        self.set_font('Helvetica', 'B', 14)
        self.cell(0, 20, clean_text('External Examiner'), 0, 1, 'L')
        self.ln(20)
        self.cell(0, 20, clean_text('Date: _____________'), 0, 1, 'L')

    def add_acknowledgement(self):
        self.add_page()
        self.set_font('Helvetica', 'B', 22)
        self.ln(80)
        self.cell(0, 20, clean_text('ACKNOWLEDGEMENT'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', '', 14)
        ack = (
            "I would like to express my sincere gratitude to all those who have contributed to the successful completion of this Summer Industry Internship - I project.\n\n"
            "I am grateful to Dr. T. Venkat Narayana Rao, Head of the Department, CSE-AIML, for providing me with the necessary facilities and guidance throughout the project.\n\n"
            "I would like to extend my heartfelt thanks to my project guide Mrs. G. Anusha, Assistant Professor, Department of CSE-AIML, for her invaluable guidance, constant encouragement, and support throughout the project duration.\n\n"
            "I also thank the faculty members of the Department of CSE-AIML for their suggestions and constructive criticism.\n\n"
            "Finally, I thank my family and friends for their continuous support."
        )
        self.multi_cell(0, 18, clean_text(ack), align='J')
        self.ln(20)
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 20, clean_text('SAI CHANDRA'), 0, 1, 'R')
        self.cell(0, 20, clean_text('(23311A6664)'), 0, 1, 'R')

    def add_abstract(self):
        self.add_page()
        self.set_font('Helvetica', 'B', 22)
        self.ln(80)
        self.cell(0, 20, clean_text('ABSTRACT'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', '', 14)
        abstract = (
            "Traffic congestion is a major issue in modern urban areas, leading to lost time, increased fuel consumption, and environmental pollution. "
            "Accurate prediction of traffic volume can help in better traffic management and urban planning.\n\n"
            "This project develops a Machine Learning model to predict traffic volume based on factors such as date, time, weather conditions, and holiday status. "
            "The system utilizes the Random Forest Regressor algorithm, known for its high accuracy and ability to handle non-linear relationships in data.\n\n"
            "The application is built using Python and Streamlit, providing an interactive interface. Users can input parameters like temperature, rainfall, and time of day to get real-time predictions. The system includes comprehensive data visualizations to analyze traffic patterns.\n\n"
            "The model achieved an R-squared score of approximately 0.93 on test data, demonstrating effectiveness in predicting traffic volume."
        )
        self.multi_cell(0, 18, clean_text(abstract), align='J')
        self.ln(15)
        self.set_font('Helvetica', 'B', 12)
        self.write(12, clean_text('Keywords: '))
        self.set_font('Helvetica', '', 12)
        self.write(12, clean_text('Machine Learning, Random Forest, Traffic Prediction, Streamlit, Python, Data Visualization.'))

    def add_code_analysis(self):
        self.add_page()
        self.set_font('Helvetica', 'B', 22)
        self.ln(80)
        self.cell(0, 20, clean_text('CODE ANALYSIS'), 0, 1, 'C')
        self.ln(30)
        self.set_font('Helvetica', '', 14)
        analysis = (
            "The project consists of a Streamlit web application (`app.py`) that loads traffic data, preprocesses it, trains a Random Forest Regressor model, and provides interactive visualizations. "
            "Key preprocessing steps include converting timestamps, extracting hour, handling holidays, and encoding weather conditions using `LabelEncoder`. "
            "The model training uses an 80/20 train-test split with 200 trees and a maximum depth of 20, achieving an R² score of ~0.93. "
            "A console script (`traffic.py`) offers similar functionality without the UI, allowing command‑line predictions. "
            "Both scripts rely on the dataset `Metro_Interstate_Traffic_Volume_test.csv` and store the trained model and encoders as pickle files."
        )
        self.multi_cell(0, 18, clean_text(analysis), align='J')
        self.ln(20)

    def add_placeholder_chapters(self, count, title_prefix):
        for i in range(count):
            self.add_page()
            self.set_font('Helvetica', 'B', 20)
            self.ln(80)
            self.cell(0, 20, f"{title_prefix} {i+1}", 0, 1, 'C')
            self.ln(30)
            self.set_font('Helvetica', '', 14)
            self.multi_cell(0, 18, clean_text("(Content to be filled based on project details.)"), align='J')

    def build_report(self):
        self.add_title_page()
        self.add_certificate()
        self.add_acknowledgement()
        self.add_abstract()
        self.add_code_analysis()
        remaining = 31 - self.page_no()
        self.add_placeholder_chapters(remaining, "Chapter")

def create_pptx():
    prs = Presentation()
    # Title slide
    title_slide = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide)
    slide.shapes.title.text = "Traffic Volume Prediction Model"
    slide.placeholders[1].text = "Report – Sai Chandra (23311A6664)"
    # Certificate slide
    bullet = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet)
    slide.shapes.title.text = "Bonafide Certificate"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "This is to certify that Mr. SAI CHANDRA (23311A6664), student of I B.Tech CSE-AIML I Semester, has successfully completed Summer Industry Internship - I on \"Traffic Volume Prediction Model\" in partial fulfillment of the academic requirement of the Jawaharlal Nehru Technological University Hyderabad during the year 2025."
    # Acknowledgement slide
    slide = prs.slides.add_slide(bullet)
    slide.shapes.title.text = "Acknowledgement"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "I would like to express my sincere gratitude to all those who have contributed to the successful completion of this Summer Industry Internship - I project.\n\nI am grateful to Dr. T. Venkat Narayana Rao, Head of the Department, CSE-AIML, for providing me with the necessary facilities and guidance throughout the project.\n\nI would like to extend my heartfelt thanks to my project guide Mrs. G. Anusha, Assistant Professor, Department of CSE-AIML, for her invaluable guidance, constant encouragement, and support throughout the project duration.\n\nI also thank the faculty members of the Department of CSE-AIML for their suggestions and constructive criticism.\n\nFinally, I thank my family and friends for their continuous support."
    # Abstract slide
    slide = prs.slides.add_slide(bullet)
    slide.shapes.title.text = "Abstract"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "Traffic congestion is a major issue in modern urban areas, leading to lost time, increased fuel consumption, and environmental pollution. Accurate prediction of traffic volume can help in better traffic management and urban planning.\n\nThis project develops a Machine Learning model to predict traffic volume based on factors such as date, time, weather conditions, and holiday status. The system utilizes the Random Forest Regressor algorithm, known for its high accuracy and ability to handle non-linear relationships in data.\n\nThe application is built using Python and Streamlit, providing an interactive interface. Users can input parameters like temperature, rainfall, and time of day to get real-time predictions. The system includes comprehensive data visualizations to analyze traffic patterns.\n\nThe model achieved an R-squared score of approximately 0.93 on test data, demonstrating effectiveness in predicting traffic volume."
    # Code Analysis slide
    slide = prs.slides.add_slide(bullet)
    slide.shapes.title.text = "Code Analysis"
    tf = slide.shapes.placeholders[1].text_frame
    tf.text = "The project consists of a Streamlit web application (`app.py`) that loads traffic data, preprocesses it, trains a Random Forest Regressor model, and provides interactive visualizations. Key preprocessing steps include converting timestamps, extracting hour, handling holidays, and encoding weather conditions using `LabelEncoder`. The model training uses an 80/20 train-test split with 200 trees and a maximum depth of 20, achieving an R² score of ~0.93. A console script (`traffic.py`) offers similar functionality without the UI, allowing command‑line predictions. Both scripts rely on the dataset `Metro_Interstate_Traffic_Volume_test.csv` and store the trained model and encoders as pickle files."
    # Placeholder chapters to reach 31 slides total
    while len(prs.slides) < 31:
        slide = prs.slides.add_slide(bullet)
        slide.shapes.title.text = f"Chapter {len(prs.slides)-4}"
        slide.shapes.placeholders[1].text = "(Content to be filled based on project details.)"
    prs.save(OUTPUT_PPTX)
    print(f"PPTX generated: {OUTPUT_PPTX}")

if __name__ == "__main__":
    pdf = ReportPDF()
    pdf.build_report()
    pdf.output(OUTPUT_PDF)
    print(f"PDF generated: {OUTPUT_PDF}")
    create_pptx()
