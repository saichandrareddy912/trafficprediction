import json
import sys
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextBoxHorizontal, LTChar, LTAnno

def extract_layout(pdf_path):
    layout_data = []
    for page_number, page_layout in enumerate(extract_pages(pdf_path), start=1):
        page_info = {
            "page": page_number,
            "width": page_layout.bbox[2],
            "height": page_layout.bbox[3],
            "texts": []
        }
        for element in page_layout:
            if isinstance(element, LTTextBoxHorizontal):
                for text_line in element:
                    line_text = ''
                    fonts = []
                    for char in text_line:
                        if isinstance(char, LTChar):
                            line_text += char.get_text()
                            fonts.append({
                                "fontname": char.fontname,
                                "size": char.size,
                                "x0": char.bbox[0],
                                "y0": char.bbox[1]
                            })
                        elif isinstance(char, LTAnno):
                            line_text += char.get_text()
                    if line_text.strip():
                        page_info["texts"].append({
                            "text": line_text,
                            "fonts": fonts
                        })
        layout_data.append(page_info)
    return layout_data

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_layout.py <pdf_path>")
        sys.exit(1)
    pdf_path = sys.argv[1]
    data = extract_layout(pdf_path)
    json_path = pdf_path.replace('.pdf', '_layout.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Layout extracted to {json_path}")
