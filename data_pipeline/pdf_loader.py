import fitz  # PyMuPDF
import re
import pymupdf4llm



def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)

    full_text = ""
    first_page_text = doc[0].get_text()
    for page in doc:
        full_text += page.get_text()

    return full_text, first_page_text


def extract_chapter_name(pdf_path):
    doc = fitz.open(pdf_path)
    page = doc.load_page(0)

    blocks = page.get_text("dict")["blocks"]

    max_size = 0
    title_lines = []

    for block in blocks:
        if "lines" not in block:
            continue

        for line in block["lines"]:
            for span in line["spans"]:

                text = span["text"].strip()
                size = span["size"]

                if len(text) <= 3:
                    continue

                if "chapter" in text.lower():
                    continue

                # If we find bigger font → reset
                if size > max_size:
                    max_size = size
                    title_lines = [text]

                # If same font size → append
                elif size == max_size:
                    title_lines.append(text)

    doc.close()

    chapter_title = " ".join(title_lines)
    return chapter_title if chapter_title else "Unknown Chapter"

def extract_markdown_from_pdf(pdf_path):
    md_text = pymupdf4llm.to_markdown(pdf_path)
    return md_text


import re

def extract_headings_and_subheadings(text):

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    heading = None
    subheading = None

    results = []

    buffer = []

    for line in lines:

        if re.match(r'^\d+\.\d+\s+', line):  # Heading (10.1)

            if buffer:
                results.append({
                    "heading": heading,
                    "subheading": subheading,
                    "content": " ".join(buffer)
                })
                buffer = []

            heading = line
            subheading = None

        elif re.match(r'^\d+\.\d+\.\d+\s+', line):  # Subheading (10.1.1)

            if buffer:
                results.append({
                    "heading": heading,
                    "subheading": subheading,
                    "content": " ".join(buffer)
                })
                buffer = []

            subheading = line

        else:
            buffer.append(line)

    if buffer:
        results.append({
            "heading": heading,
            "subheading": subheading,
            "content": " ".join(buffer)
        })

    return results