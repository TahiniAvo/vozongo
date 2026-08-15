# Triage & Patient Prioritization Functionality

## What It Does
Once a patient has a brain severity score (0-100), this system decides how urgent they are. It then organizes patients into a waiting queue so the sickest patients get seen first by doctors.

## Simple Explanation
Imagine a hospital waiting room. Three patients arrive:
- Patient A: Brain score 78 (very concerning)
- Patient B: Brain score 25 (minor concerns)
- Patient C: Brain score 45 (moderate concerns)

This triage system would call them in this order: **Patient A (most urgent) → Patient C → Patient B** 

Instead of first-come-first-served, the sickest go first.

## Three Urgency Categories

### 🔴 URGENT (Score 65-100)
**Patient needs:**
- Specialist appointment within **48 hours**
- Immediate arrangement for transport if needed
- Family notification

**Examples of scores that trigger this:**
- 78, 82, 95, 65

### 🟡 MODÉRÉ (Score 35-64)
**Patient needs:**
- Specialist appointment within **2 weeks**
- Regular monitoring in the meantime
- Precautions recommended

**Examples of scores that trigger this:**
- 45, 50, 38, 64

### 🟢 STABLE (Score 0-34)
**Patient needs:**
- Local preventive care
- Check-in every **4 weeks**
- Continue normal activities

**Examples of scores that trigger this:**
- 5, 20, 32, 0

## Smart Waiting Queue System

The system uses a **Priority Queue** (called a "Heap" in computer science) that works like this:

```
Patients arriving throughout the day:
9:00 AM - Jean arrives, score 45 → Queue: [Jean]
9:15 AM - Marie arrives, score 25 → Queue: [Jean, Marie] 
         (Jean still comes first - he's more urgent)
9:30 AM - Pierre arrives, score 78 → Queue: [Pierre, Jean, Marie]
         (Pierre is now first - he's most urgent)
9:45 AM - Doctor calls next patient → Pierre is called
         Queue now: [Jean, Marie]
10:00 AM - Doctor calls next patient → Jean is called
         Queue now: [Marie]
```

## Features of the Queue

✅ **Always finds the most urgent patient instantly**

✅ **Doesn't need to look through entire list**

✅ **If two patients have same score, earlier arrival goes first** (stable ordering)

✅ **Automatically maintains order as patients are added/removed**

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/modules/triage/`

**Main File:**
- 📄 **File:** `triage_heap.py` - Contains everything for patient prioritization

**Also in Web Interface:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/web/`
- 📄 **File:** `script.js` - JavaScript version for web browser, lines 266-284

## Using The System

### Step 1: Classify a Patient
```
Input: Score 62
Output: MODÉRÉ - Consultation spécialisée dans les 2 semaines
```

### Step 2: Add Patient to Queue
```
queue = TriageHeap()
queue.ajouter("Marie RASOA", 45)
queue.ajouter("Jean RAKOTO", 78)
```

### Step 3: Get Most Urgent Patient
```
next_patient = queue.suivant()  
→ Returns Jean (score 78, most urgent)
```

### Step 4: Check How Many Waiting
```
remaining = queue.taille()  
→ Returns "5 patients waiting"
```

## Error Checking

The system validates:
- ✅ Scores are between 0-100
- ✅ Patient has a name
- ✅ Queue isn't empty before pulling next patient

## How It Connects To Other Parts

→ **EEG Analysis** produces a score (e.g., 78)

→ **Triage System** converts score to category (URGENT)

→ **If URGENT or MODÉRÉ:** Geography system finds nearby doctors

→ **Export System** creates PDF with the category and recommendation

→ **Database** stores the category for the patient's medical record



