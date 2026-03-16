import re
from langchain_core.documents import Document

def chunk_text(text, chapter_name=None):

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    docs = []

    current_heading = None
    current_subheading = None
    buffer = []

    for line in lines:

        # remove noise
        if "Reprint" in line:
            continue
        if line.startswith("Figure"):
            continue

        # MAIN HEADING
        # Example: 12.3 FORCE ON A CURRENT-CARRYING CONDUCTOR
        if re.match(r'^\d+\.\d+\s+[A-Z]', line):

            if buffer:
                docs.append(
                    Document(
                        page_content=" ".join(buffer),
                        metadata={
                            "chapter": chapter_name,
                            "heading": current_heading,
                            "subheading": current_subheading
                        }
                    )
                )
                buffer = []

            current_heading = line
            current_subheading = None
            continue

        # ACTIVITY SUBHEADING
        # Example: Activity 12.7
        if re.match(r'^Activity\s+\d+\.\d+', line, re.IGNORECASE):

            if buffer:
                docs.append(
                    Document(
                        page_content=" ".join(buffer),
                        metadata={
                            "chapter": chapter_name,
                            "heading": current_heading,
                            "subheading": current_subheading
                        }
                    )
                )
                buffer = []

            current_subheading = line
            continue

        # SUBSECTION
        # Example: 12.3.1 Something
        if re.match(r'^\d+\.\d+\.\d+\s+', line):

            if buffer:
                docs.append(
                    Document(
                        page_content=" ".join(buffer),
                        metadata={
                            "chapter": chapter_name,
                            "heading": current_heading,
                            "subheading": current_subheading
                        }
                    )
                )
                buffer = []

            current_subheading = line
            continue

        buffer.append(line)

    # last chunk
    if buffer:
        docs.append(
            Document(
                page_content=" ".join(buffer),
                metadata={
                    "chapter": chapter_name,
                    "heading": current_heading,
                    "subheading": current_subheading
                }
            )
        )

    return docs