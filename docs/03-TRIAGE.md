# Triage Module

## What It Does
This module takes a patient's brain analysis score and decides how urgent their case is. It's like a priority system for a hospital waiting room - it sorts patients so the sickest get seen first.

## In Simple Terms
After a brain analysis produces a score (0-100), this module:
1. **Decides** which category the patient falls into (urgent/moderate/stable)
2. **Recommends** what action to take (see specialist immediately, or later)
3. **Manages a queue** of patients by urgency

## Location
- **Folder:** `/modules/triage/`
- **Main File:** `triage_heap.py`

## The Classification System

### Score Ranges
Based on the brain analysis score, patients are placed in categories:

| Score | Category | Recommended Action | Timeframe |
|-------|----------|-------------------|-----------|
| 65-100 | **URGENT** | Specialized consultation | Within 48 hours |
| 35-64 | **MODERATE** | Specialized consultation | Within 2 weeks |
| 0-34 | **STABLE** | Local preventive care | Check every 4 weeks |

## How It Works

### Classification (`classer()` function)
- Input: A score from 0-100
- Output: A category name and recommended action message

Example:
```
Score: 78 → URGENT → "Consultation specialisee recommandee dans les 48 heures"
Score: 45 → MODERATE → "Consultation specialisee recommandee dans les 2 semaines"
Score: 20 → STABLE → "Suivi local preventif recommande toutes les 4 semaines"
```

### Priority Queue (`TriageHeap` class)
This uses a special data structure (heap) to manage a waiting list of patients:

**What It Does:**
- Stores multiple patients with their scores
- Always gives you the most urgent patient first
- Maintains order based on severity and arrival time

**How to Use It:**
```
1. Create a new priority queue
   queue = TriageHeap()

2. Add patients as they arrive
   queue.ajouter(patient_marie, score=45)
   queue.ajouter(patient_jean, score=78)
   queue.ajouter(patient_paul, score=20)

3. Call patients in priority order
   next_patient = queue.suivant()  → Returns Jean (78 - most urgent)
   next_patient = queue.suivant()  → Returns Marie (45 - next)
   next_patient = queue.suivant()  → Returns Paul (20 - last)
```

**Key Features:**
- `ajouter()` - Add a patient to the queue
- `suivant()` - Get the next patient to see (removes them from queue)
- `est_vide()` - Check if queue is empty
- `taille()` - See how many patients waiting

## Why "Heap"?
A heap is a tree structure where:
- The top always contains the most urgent case
- New patients are added efficiently (fast)
- Finding the next patient is always fast, no matter how many are waiting
- It automatically keeps itself organized

## Example Scenario

```
Emergency Room on Tuesday Morning

9:00 AM - Patient arrives with score 25
         Queue: [20-Paul]

9:15 AM - Patient arrives with score 78
         Queue: [78-Jean, 20-Paul]  ← Jean is now top (most urgent)

9:30 AM - Patient arrives with score 45
         Queue: [78-Jean, 45-Marie, 20-Paul]  ← Jean still on top

9:31 AM - Doctor calls next patient
         next = queue.suivant() → Jean (78) is called
         Queue now: [45-Marie, 20-Paul]

9:50 AM - Doctor calls next patient
         next = queue.suivant() → Marie (45) is called
         Queue now: [20-Paul]
```

## Error Handling
- Rejects scores outside 0-100 range
- Won't add patients with no name
- Prevents empty queue operations (returns None if empty)

## Integration with Other Modules
```
EEG Analysis (produces score 0-100)
         ↓
Triage.classer() (determines urgency category)
         ↓
If URGENT or MODERATE:
   → Find nearby neurologists (Geography module)
   → Create PDF report (Export module)
         ↓
If not urgent yet:
   → Store in database
   → Schedule regular check-ups
```



