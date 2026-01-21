import markdown
from xhtml2pdf import pisa
import os

def convert_md_to_pdf(source_md, output_pdf):
    # 1. Read Markdown file
    with open(source_md, 'r', encoding='utf-8') as f:
        text = f.read()

    # 2. Convert Markdown to HTML
    html = markdown.markdown(text, extensions=['tables'])

    # 3. Add some basic styling
    html_with_style = f"""
    <html>
    <head>
    <style>
        body {{
            font-family: Helvetica, sans-serif;
            font-size: 12pt;
            line-height: 1.5;
        }}
        h1, h2, h3 {{
            color: #2c3e50;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px;
            font-family: monospace;
        }}
        pre {{
            background-color: #f4f4f4;
            padding: 10px;
            white-space: pre-wrap;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        th {{
            background-color: #f2f2f2;
        }}
    </style>
    </head>
    <body>
    {html}
    </body>
    </html>
    """

    # 4. Convert HTML to PDF
    with open(output_pdf, "wb") as result_file:
        pisa_status = pisa.CreatePDF(
            html_with_style,                # the HTML to convert
            dest=result_file                # file handle to recieve result
        )

    # 5. Check for errors
    if pisa_status.err:
        print(f"Error converting PDF: {pisa_status.err}")
    else:
        print(f"Successfully created {output_pdf}")

if __name__ == "__main__":
    convert_md_to_pdf("PROJECT_REPORT.md", "PROJECT_REPORT.pdf")
