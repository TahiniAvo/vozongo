# VOZONGO 2035 - Backend Documentation Index

## 🗂️ All Documentation Files

| Document | Purpose | Audience |
|----------|---------|----------|
| **[README.md](README.md)** | Complete overview and how everything connects | Everyone |
| **[BACKEND_EEG_ANALYSIS.md](BACKEND_EEG_ANALYSIS.md)** | Brain signal generation and analysis | Developers, Clinical Staff |
| **[BACKEND_DATABASE.md](BACKEND_DATABASE.md)** | Patient records and data storage | IT Staff, Developers |
| **[BACKEND_TRIAGE.md](BACKEND_TRIAGE.md)** | Patient prioritization system | Doctors, Clinic Staff |
| **[BACKEND_GEOGRAPHY.md](BACKEND_GEOGRAPHY.md)** | Finding nearby neurologists | Doctors, Clinic Staff |
| **[BACKEND_SEARCH.md](BACKEND_SEARCH.md)** | Searching patient records | Clinic Staff, Developers |
| **[BACKEND_SYNCHRONIZATION.md](BACKEND_SYNCHRONIZATION.md)** | Server sync and data sharing | IT Staff, Ministry Officials |
| **[BACKEND_EXPORT.md](BACKEND_EXPORT.md)** | PDF report generation | Doctors, Clinic Staff |

---

## 📁 Code Location Summary

```
VOZONGO Backend Structure:

/c/esmia/vozongo_2035/
├── modules/
│   ├── analyse_eeg/              → EEG Analysis [Read: BACKEND_EEG_ANALYSIS.md]
│   ├── base_donnees/             → Database [Read: BACKEND_DATABASE.md]
│   ├── triage/                   → Triage System [Read: BACKEND_TRIAGE.md]
│   ├── geographie/               → Geography [Read: BACKEND_GEOGRAPHY.md]
│   ├── recherche/                → Search [Read: BACKEND_SEARCH.md]
│   ├── synchronisation/          → Synchronization [Read: BACKEND_SYNCHRONIZATION.md]
│   └── export/                   → Export [Read: BACKEND_EXPORT.md]
├── donnees/                      → Patient database & sync files
├── exports/                      → Generated PDF reports
├── app/                      → Demo & setup scripts
├── app/web/                      → Web interface
└── docs/                         → Documentation (this folder)
```

---

## 🎯 Start Here Based on Your Role

### 👨‍⚕️ **Doctor / Clinical Staff**
You use the system to analyze patients. Start with:
1. [README.md](README.md) - Understand the overall process
2. [BACKEND_TRIAGE.md](BACKEND_TRIAGE.md) - How urgency is decided
3. [BACKEND_EXPORT.md](BACKEND_EXPORT.md) - The reports you'll generate

### 🏥 **IT Manager / System Administrator**
You maintain the system. Read in order:
1. [README.md](README.md) - Overview
2. [BACKEND_DATABASE.md](BACKEND_DATABASE.md) - Where data is stored
3. [BACKEND_SYNCHRONIZATION.md](BACKEND_SYNCHRONIZATION.md) - Server sync
4. [BACKEND_GEOGRAPHY.md](BACKEND_GEOGRAPHY.md) - Doctor directory

### 💻 **Software Developer / Programmer**
You extend or modify the system. Priority reading:
1. [README.md](README.md) - System architecture
2. [BACKEND_EEG_ANALYSIS.md](BACKEND_EEG_ANALYSIS.md) - Core algorithm
3. [BACKEND_TRIAGE.md](BACKEND_TRIAGE.md) - Priority queue
4. [BACKEND_GEOGRAPHY.md](BACKEND_GEOGRAPHY.md) - Dijkstra algorithm
5. All others for context

### 📊 **Ministry / Policy Official**
You monitor public health statistics. Focus on:
1. [README.md](README.md) - System overview
2. [BACKEND_SYNCHRONIZATION.md](BACKEND_SYNCHRONIZATION.md) - Data collection
3. [BACKEND_TRIAGE.md](BACKEND_TRIAGE.md) - Case categories

---

## 💡 Quick References

### **Algorithm Used In Each Module**
- **EEG Analysis** - Segment Tree (for efficient peak finding)
- **Triage** - Binary Heap (for priority queue)
- **Geography** - Dijkstra's Algorithm (for shortest paths)
- **Search** - Boyer-Moore Algorithm (for fast text matching)

### **Data Files**
- **Patient Database** - `/donnees/vozongo.sqlite` (SQLite format)
- **Sync Status** - `/donnees/synchronisation_locale.json` (JSON format)
- **Reports** - `/exports/rapport_*.pdf` (PDF format)

### **Key Technologies**
- **Language** - Python (backend), JavaScript (web frontend)
- **Database** - SQLite (local, no server needed)
- **Reports** - ReportLab (PDF generation)
- **Maps** - Pre-calculated routes (no API calls)

---

## 📖 Reading Tips

✅ **For a quick overview:** Start with README.md (15 minutes)

✅ **For understanding one feature:** Read its dedicated document (10 minutes each)

✅ **For full mastery:** Read all 8 documents in order (1-2 hours)

✅ **For reference:** Use this index to jump to specific topics

---

## 🔍 Topic-Based Navigation

**Want to understand...**

- **How patients get analyzed?** → [BACKEND_EEG_ANALYSIS.md](BACKEND_EEG_ANALYSIS.md)
- **How patients are prioritized?** → [BACKEND_TRIAGE.md](BACKEND_TRIAGE.md)
- **How doctors are found?** → [BACKEND_GEOGRAPHY.md](BACKEND_GEOGRAPHY.md)
- **How data is stored?** → [BACKEND_DATABASE.md](BACKEND_DATABASE.md)
- **How reports are created?** → [BACKEND_EXPORT.md](BACKEND_EXPORT.md)
- **How privacy is protected?** → [BACKEND_SYNCHRONIZATION.md](BACKEND_SYNCHRONIZATION.md)
- **How data is searched?** → [BACKEND_SEARCH.md](BACKEND_SEARCH.md)
- **How offline/online works?** → [README.md](README.md) + [BACKEND_SYNCHRONIZATION.md](BACKEND_SYNCHRONIZATION.md)

---

## ✍️ Documentation Style

All documents are written:
- ✅ **Simply** - No jargon, explanations for all concepts
- ✅ **Completely** - Step-by-step examples and workflows
- ✅ **Practically** - Real use cases and scenarios
- ✅ **Visually** - Tables, diagrams, and formatted code blocks

---

**Navigation:** [← Back to Main README](README.md)



