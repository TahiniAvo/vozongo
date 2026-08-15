# Local Database Functionality

## What It Does
This system component stores and retrieves patient information in a local database. It's like a digital filing cabinet that keeps all medical records organized and searchable.

## Simple Explanation
Every piece of important information gets saved: patient names, their medical reasons for visiting, brain analysis results, nearby doctors' contact info, and even where generated reports were saved. The database prevents duplicate entries and makes sure data is related correctly (a patient can't have an analysis without having a medical folder, for example).

## What Gets Stored

### Patient Records
- Name, birth date, gender
- Phone number, email address
- Home address and city

### Medical Folders  
- Why the patient came in (reason for visit)
- Doctor's observations and notes
- Links to the patient's record

### Brain Analysis Results
- The severity score (0-100)
- The category (URGENT/MODÉRÉ/STABLE)
- The doctor's recommendation
- When the analysis was done

### Neurologist Directory
- Doctor's name and credentials
- Phone and email
- Which city they work in
- Are they available right now?

### Export Records
- When a PDF report was created
- Where it was saved on the computer
- Which patient's case it belongs to

## Data Example: Patient Journey

```
Monday 9:00 AM
→ Patient "Marie RASOA" arrives at clinic
→ Added to Patient table

Monday 9:15 AM
→ Doctor creates a medical folder
→ Notes: "Patient complaining of persistent headaches"

Monday 9:30 AM
→ Brain analysis run
→ Score: 45.5 (MODÉRÉ category)
→ Result saved to database

Monday 10:00 AM
→ PDF report generated
→ Path saved: /exports/rapport_marie_20260601.pdf

Tuesday (if needed)
→ Another analysis done
→ New score: 42.1 (still MODÉRÉ)
→ System now shows entire history for Marie
```

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/base_donnees/`

**Main File:**
- 📄 **File:** `base_locale.py` - All database functions

**Database File:**
- 📄 **Location:** `/c/esmia/vozongo_2035/donnees/vozongo.sqlite`

**Database Schema:**
- 📄 **File:** `schema.sql` - Defines the table structure (in the same folder)

## Demo Data Included

The system comes pre-loaded with test patients and doctors:

**Test Patients:**
- Marie RASOA (Antananarivo) - stable case
- Jean RAKOTO (Fenerive-Est) - urgent case  
- Paul ANDRY (Antsirabe) - moderate case

**Test Doctors:**
- Dr Hery RANAIVO (Toamasina)
- Dr Mina RAZAFY (Antananarivo)
- Dr Ando SOLO (Mahajanga)

## Safety Features

✅ **Prevents orphaned data** - Can't have a brain analysis without a patient and medical folder

✅ **Prevents duplicates** - Won't add the same patient twice

✅ **Timestamping** - Automatically records when records are created

✅ **Synchronization tracking** - Records when data was last synced with the central server

## How It Connects To Other Parts

→ **EEG Analysis** saves results here → **Triage** reads the results

→ **Database** has patient location → **Geography** uses it to find nearby doctors

→ **All results** get stored here → **Export** reads them to create PDF reports

→ **Synchronization** system queries this database to gather statistics to send to the server



