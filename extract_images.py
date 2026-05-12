import fitz # PyMuPDF
import os
import json

pdf_path = "Exibit .pdf"
output_dir = "public/portfolio_images"
os.makedirs(output_dir, exist_ok=True)

try:
    doc = fitz.open(pdf_path)
    print(f"Opened PDF successfully. Number of pages: {len(doc)}")
    
    extracted_text = []
    image_count = 0
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Extract text
        text = page.get_text("text")
        if text.strip():
            extracted_text.append(f"--- Page {page_num + 1} ---\n{text.strip()}")
            
        # Extract images
        image_list = page.get_images(full=True)
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            image_filename = f"page_{page_num + 1}_img_{img_index + 1}.{image_ext}"
            image_filepath = os.path.join(output_dir, image_filename)
            
            with open(image_filepath, "wb") as f:
                f.write(image_bytes)
            
            image_count += 1
            
    print(f"Extracted {image_count} images to {output_dir}")
    
    # Save text for reference
    with open("pdf_text.txt", "w", encoding="utf-8") as f:
        f.write("\n\n".join(extracted_text))
    print("Extracted text to pdf_text.txt")
    
except Exception as e:
    print(f"Error: {e}")
