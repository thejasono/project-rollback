import os
import time
import json
import torch
from pathlib import Path
from docling.document_converter import DocumentConverter, InputFormat, PdfFormatOption, PdfPipelineOptions
from langchain_docling import DoclingLoader
from langchain_docling.loader import ExportType

# --- Configuration ---
INPUT_DIR = Path("C:/Users/Win1122h2/Documents/Foundry/Programming Superfolder/University of Birmingham CompSci MSC/Modules/Summer Project/Papers We Will Be Using for the AI ChatBOT/raw_pdfs")
OUTPUT_DIR = Path("C:/Users/Win1122h2/Documents/Foundry/Programming Superfolder/University of Birmingham CompSci MSC/Modules/Summer Project/Papers We Will Be Using for the AI ChatBOT/cleaned_txt_chunks")

OUTPUT_DIR.mkdir(exist_ok=True, parents=True)

# --- GPU Check ---
use_gpu = torch.cuda.is_available()
if use_gpu:
    device_name = torch.cuda.get_device_name(0)
    print(f"✅ GPU detected: {device_name}")
else:
    print("❌ GPU not available. OCR will run on CPU.")

def print_vram_usage(tag=""):
    allocated = torch.cuda.memory_allocated(0) / 1024**2
    reserved = torch.cuda.memory_reserved(0) / 1024**2
    print(f"🧠 [{tag}] VRAM Used: {allocated:.2f} MB | Reserved: {reserved:.2f} MB")

# --- OCR Converter ---
converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            do_ocr=True,
            do_table_structure=True
        )
    },
    pipeline_options=PdfPipelineOptions(
        device="cuda" if use_gpu else "cpu"
    )
)

# --- Convert PDFs ---
md_paths = []
for filepath in INPUT_DIR.rglob("*.pdf"):
    print(f"\n📄 Converting {filepath.name}...")
    start = time.time()
    if use_gpu:
        print_vram_usage("Before")

    result = converter.convert(str(filepath))

    if use_gpu:
        print_vram_usage("After")
    elapsed = time.time() - start
    print(f"✅ Finished {filepath.name} in {elapsed:.2f} seconds")

    # Export markdown
    md = result.document.export_to_markdown()
    out_md = OUTPUT_DIR / (filepath.stem + ".md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write(md)
    md_paths.append(str(out_md))
