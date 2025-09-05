# OCR + Credit Document Validation Pipeline

Created by **Brakjate Parvature**

This project demonstrates:
- ✅ OCR extraction from documents (bank statements, payslips)
- ✅ Data validation logic (field matching, regex, consistency checks)
- ✅ Integration simulation with credit scoring systems (mocked API call)
- ✅ HITL (Human-in-the-loop) TypeScript Dashboard

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/import/project?template=https://github.com/brakjatequantumcore-afk/OCR_Credit_Validation_Pipeline)

## Structure

- `notebooks/ocr_pipeline.ipynb`: Exploratory OCR and validation steps.
- `scripts/ocr_extraction.py`: Python script to extract data from PDFs using Tesseract.
- `scripts/credit_validation.py`: Rules and logic for matching fields and validating formats.
- `scripts/api_credit_score.py`: Simulated API request to a credit scoring service.
- `data/sample_statement.pdf`: Sample document for processing.
- `dashboard/`: TypeScript + Node.js dashboard simulating review/approval (HITL).

## How to run

Install dependencies:

```bash
pip install pytesseract pdf2image pillow fastapi uvicorn
```

Run the pipeline:

```bash
python scripts/ocr_extraction.py
python scripts/credit_validation.py
python scripts/api_credit_score.py
```

Run dashboard:

```bash
cd dashboard
npm install
npm run dev
```

---
**Note**: This is a demonstration project for OCR, validation, LLM + HITL pipeline development.