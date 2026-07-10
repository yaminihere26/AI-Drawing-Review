import re


def extract_metadata(text):
    metadata = {}

    drawing = re.search(r"Drawing\s*Number\s*:\s*(.*)", text, re.IGNORECASE)
    revision = re.search(r"Revision\s*:\s*(.*)", text, re.IGNORECASE)
    date = re.search(r"Date\s*:\s*(.*)", text, re.IGNORECASE)

    metadata["drawing_number"] = drawing.group(1).strip() if drawing else None
    metadata["revision"] = revision.group(1).strip() if revision else None
    metadata["date"] = date.group(1).strip() if date else None

    return metadata
