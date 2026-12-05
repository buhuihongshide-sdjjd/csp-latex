import pymupdf

for filename in ["std.pdf", "day1.pdf"]:
    doc = pymupdf.open(filename)
    print(f"\n--- {filename} ---")

    page = doc[3]
    data = page.get_text("dict")

    for block in data["blocks"]:
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                if span["text"].strip():
                    print(
                        repr(span["text"]),
                        span["font"],
                        span["size"]
                    )