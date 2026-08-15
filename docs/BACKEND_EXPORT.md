# PDF Report Export Functionality

## What It Does
This system creates professional PDF reports that document the patient analysis results. The report includes patient info, brain analysis score, urgency category, recommendations, and nearby neurologist suggestions - everything a doctor needs on paper.

## Simple Explanation
After a patient goes through the analysis process, this system creates a printable report (PDF file). Think of it like a medical lab report you'd get at a hospital - it has all the important findings, conclusions, and next steps documented in a professional format.

The report includes:
- Patient identification
- Brain analysis results and severity score
- Urgency category and medical recommendation
- List of nearby neurologists with distances
- Important medical disclaimers

## Report Structure

### Section 1: Header
```
VOZONGO 2035
Rapport local d'aide au triage neurologique
(Date and time of generation)
```

### Section 2: Patient Information
- Unique patient identifier
- Patient name
- Patient location/city
- Contact information

### Section 3: EEG Analysis Results
- Severity score (0-100)
- Urgency category (URGENT/MODÉRÉ/STABLE)
- Medical recommendation with specific timeframe
- Optional clinical notes

### Section 4: Suggested Neurologists
If the patient is URGENT or MODÉRÉ, the report lists nearby doctors:
- Doctor name
- City location
- Distance (in kilometers)
- Contact phone number
- Route to reach them

### Section 5: Medical Disclaimer
```
"VOZONGO is not a medical diagnosis tool. 
The final decision remains human.
This report is for triage aid only."
```

## Real Example Report

```
═══════════════════════════════════════════════════════════
VOZONGO 2035
Rapport local d'aide au triage neurologique
Date: 01/06/2026 09:30

1. Informations patient
   ID: 2
   Nom: Jean RAKOTO
   Localisation: Fenerive-Est
   Contact: 034 00 000 11

2. Résultat de l'analyse EEG
   Score: 78.50 / 100
   Catégorie: URGENT
   Recommandation: Consultation spécialisée recommandée dans les 48h
   Note: Démonstration automatique

3. Neurologues suggérés
   1. Dr RABE Hery - Toamasina - 103 km - 034 00 000 02
      Chemin: Fenerive-Est → Toamasina
   
   2. Dr RAZAFY Noro - Antananarivo - 473 km - 034 00 000 01
      Chemin: Fenerive-Est → Toamasina → Moramanga → Antananarivo

AVERTISSEMENT: Vozongo n'est pas un outil de diagnostic médical...
═══════════════════════════════════════════════════════════
```

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/export/`

**Main File:**
- 📄 **File:** `export_pdf.py` - PDF generation functions

**Output Location:**
- 📁 **Where PDFs are saved:** `/c/esmia/vozongo_2035/exports/`

**Also in Web Interface:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/web/`
- 📄 **File:** `script.js` - Functions to format and print reports

## PDF Naming Convention

Files are named: `rapport_[PATIENT_ID]_[TIMESTAMP].pdf`

Examples:
- `rapport_jean_20260601_093045.pdf` - Report for Jean, June 1 2026, 9:30:45 AM
- `rapport_marie_20260601_085123.pdf` - Report for Marie, June 1 2026, 8:51:23 AM

## Report Customization

The system can include:
- ✅ Patient information (name, location, contact)
- ✅ Analysis score and category
- ✅ Medical recommendations
- ✅ List of nearby neurologists
- ✅ Travel routes to specialists
- ✅ Clinical notes (optional)
- ✅ Custom timestamps
- ✅ Multiple pages (if many neurologists suggested)

## Key Features

🖨️ **Print-ready** - Formatted to fit standard A4 paper

📄 **Multiple pages** - Automatically creates new page if neurologist list is long

🌍 **Unicode support** - Handles French accents and special characters

🔒 **Standalone** - PDF works offline, no internet needed

📋 **Professional formatting** - Uses standard fonts and layout

## How Filenames Are Cleaned

The system safely converts patient names to filenames:
- `Marie RASOA` → `rapport_marie_rasoa_[timestamp].pdf`
- `Jean-Paul RAKOTO` → `rapport_jean_paul_rakoto_[timestamp].pdf`
- Removes special characters and converts to lowercase

This prevents filename issues on Windows or Mac systems.

## Error Handling

The system checks that:
- ✅ Patient information exists
- ✅ Score is between 0-100
- ✅ Category is valid (URGENT/MODÉRÉ/STABLE)
- ✅ Recommendations are provided
- ✅ Output folder can be created/written to

## Page Layout Details

```
Margins:     50 pixels all sides
Font:        Helvetica (standard, readable)
Title size:  18pt bold
Headings:    13pt bold
Body text:   10pt regular
Sub-text:    9pt (smaller text like routes)

Each section separated by horizontal line
Auto page break when needed for long lists
```

## How It Connects To Other Parts

→ **EEG Analysis** produces severity score

→ **Triage** classifies into urgency category

→ **Geography** suggests nearby neurologists

→ **Database** stores that PDF was created

→ **Export System** combines all data into PDF

→ **Clinic staff** receives professional report to show patient/refer to specialist

## Usage Example

```
1. Patient Jean completes analysis
   Score: 78 (URGENT)
   
2. System automatically creates PDF
   File: rapport_jean_20260601_093045.pdf
   
3. Doctor can:
   - Print and give to patient
   - Email to specialist
   - Save to patient's file
   - Print multiple copies for referrals

4. PDF shows:
   - Why patient is urgent
   - Which doctors to contact
   - How to get there
   - What to expect
```

## Paper Output

If printed to physical paper, the report is:
- **Professional looking** - Suitable for medical records
- **Complete** - Has all necessary clinical information
- **Navigable** - Doctor names and routes clearly listed
- **Archivable** - Can be filed in patient chart

## Limitations

⚠️ **Not a formal diagnosis** - Must include disclaimer

⚠️ **Requires internet to send** - PDF created offline but transmission needs network

⚠️ **Single patient only** - Cannot create batch reports for multiple patients

⚠️ **Static content** - Cannot be edited once created (PDF is read-only)



