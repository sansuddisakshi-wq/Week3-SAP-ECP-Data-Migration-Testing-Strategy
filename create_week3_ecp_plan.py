"""
Starter script for the Week 3 SAP ECP internship deliverable.
The complete detailed report is supplied as the accompanying DOCX.
This script demonstrates how to create a python-docx document in the requested folder.
Install dependency: python -m pip install python-docx
"""
from docx import Document
from pathlib import Path

OUTPUT = Path(r"C:\Users\sakshi sansuddi\OneDrive\Desktop\yuva tasks\Week3\Week3_ECP_Data_Migration_Testing_Strategy.docx")

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    doc.add_heading("Data Migration and Testing Strategy", 0)
    doc.add_paragraph("SAP SuccessFactors Employee Central Payroll – Week 3 Internship Task")
    doc.add_paragraph("Refer to the accompanying detailed report for the complete strategy, tables, controls and implementation guidance.")
    doc.save(OUTPUT)
    print(f"Created: {OUTPUT}")

if __name__ == "__main__":
    main()
