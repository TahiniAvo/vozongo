# Database Module

## What It Does
This module stores and retrieves all patient information in a local SQLite database. It's like a filing cabinet that keeps track of patients, their medical records, brain analyses, and specialist information.

## In Simple Terms
Every time something important happens (new patient, analysis result, doctor contact info), it gets saved to a database. This module:
1. **Creates** the database structure
2. **Saves** new patient data
3. **Retrieves** information when needed
4. **Prevents errors** by validating relationships between data

## Location
- **Folder:** `/app/base_donnees/`
- **Main File:** `base_locale.py`
- **Database File:** `/donnees/vozongo.sqlite`

## What's Stored in the Database

### 5 Main Tables

| Table | Purpose | What It Stores |
|-------|---------|-----------------|
| **Patient** | Patient information | Name, birth date, gender, phone, email, address, city |
| **Medical Folder** | Patient's medical case | Reason for visit, observations, linked to patient |
| **EEG Analysis** | Brain analysis results | Score (0-100), category (urgent/moderate/stable), recommendation, date |
| **Neurologist** | Specialist information | Name, phone, email, city, availability status |
| **PDF Export** | Report generation tracking | Path to saved PDF file, linked to patient case |

## How Data Flows

```
New Patient Information
         ↓
Add to "Patient" table
         ↓
Create "Medical Folder" for this patient
         ↓
Record "EEG Analysis" results
         ↓
Save "PDF Export" location
         ↓
Neurologist info synced from server
```

## Key Functions

### Adding Data
- `ajouter_patient()` - Add a new patient
- `ajouter_dossier_medical()` - Create a medical folder for a patient
- `enregistrer_analyse_eeg()` - Save brain analysis results
- `ajouter_neurologue()` - Add neurologist info
- `enregistrer_export_pdf()` - Record where PDF was saved

### Retrieving Data
- `lister_patients()` - Get all patients
- `recuperer_patient()` - Get one specific patient
- `lister_neurologues()` - Get all neurologists in database
- `lister_analyses_patient()` - Get all analyses for one patient

### Checking Data
- `patient_existe()` - Check if patient already in database
- `neurologue_existe()` - Check if neurologist already in database
- `compter_lignes()` - Count how many records in a table

## Demo Data
The system comes with 3 demo patients and 3 demo neurologists pre-loaded:

**Patients:**
- Marie RASOA (stable profile)
- Jean RAKOTO (urgent profile)
- Paul ANDRY (moderate profile)

**Neurologists:**
- Dr Hery RANAIVO (Toamasina)
- Dr Mina RAZAFY (Antananarivo)
- Dr Ando SOLO (Mahajanga)

## Safety Features
- **Foreign Key Constraints:** You can't delete a patient if analyses still reference them
- **Data Relationships:** Medical folders are always linked to actual patients
- **Automatic Timestamps:** System records when data was created and when neurologists were last synced
- **Prevents Duplicates:** Checks before adding duplicate patients or neurologists

## Example Usage

```
1. Add patient "Marie RASOA" to database
   → Gets ID = 1
   
2. Create medical folder for Marie
   → Links to patient ID 1, notes "Persistent headaches"
   
3. Run EEG analysis on Marie
   → Saves score 45.5, category "STABLE"
   → Links back to medical folder
   
4. Retrieve all of Marie's analyses
   → Query returns all brain tests done on this patient
   → Shows entire medical history
```



