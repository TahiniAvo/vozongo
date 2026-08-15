# Text Search Functionality

## What It Does
This system component quickly searches through text to find specific words or phrases. It's like the "Find" feature (Ctrl+F) in a document, but optimized to be extremely fast even in large medical records.

## Simple Explanation
Imagine you have 10,000 pages of patient medical records and need to find all mentions of "seizures" or a patient's ID number "P12345". Instead of reading every page, this system:

1. Takes the word/phrase you're looking for
2. Quickly scans through all the text
3. Tells you exactly where (line/position) the matches are found
4. Returns results instantly

## When It's Used

- **Find a patient by ID:** Search "P2024001" in all records
- **Find symptoms:** Search "headaches" or "seizures" 
- **Find doctor names:** Search "Dr RAZAFY" in neurologist database
- **Find status keywords:** Search "Available" to filter available doctors
- **Extract information:** Search "Score:" to find all analysis scores

## The Search Algorithm: Boyer-Moore

This system uses a smart algorithm called Boyer-Moore that:

✅ **Works backwards** - Scans text from right to left (sounds backwards, but it's faster!)

✅ **Skips positions** - Doesn't check every single position (like a chess player looking ahead)

✅ **Gets faster with longer search terms** - Paradoxically, searching for "neurologist" is faster than searching for "a"

## How It Works: Visual Example

```
Text in medical record:
"Dr RABE Hery works in Toamasina. Dr RAZAFY Noro works in Antananarivo."

Search for: "Dr"

Regular search would check every position:
Position 0: "D" - not matching, try next
Position 1: "r" - not matching, try next
Position 2: " " - not matching, try next
... (tedious!)

Boyer-Moore search:
Uses patterns to jump ahead
Position 0: MATCH! Found "Dr"
Skip ahead (knows next "Dr" pattern)
Position 31: MATCH! Found "Dr"

Result: Found at positions [0, 31]
```

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/modules/recherche/`

**Files Available:**
- 📄 **Primary:** `boyer_moore.py` - Fast pattern search (most used)
- 📄 **Alternative:** `table_hachage.py` - Hash table lookup
- 📄 **Alternative:** `trie.py` - Tree-based search

**Also in Web Interface:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/web/`
- 📄 **File:** `script.js` - Search functions available for web interface

## Using The Search System

### Basic Search
```
Input: Search for "RAZAFY" in all doctor records
Output: Found 2 matches
        - Position 45: "Dr RAZAFY Noro"
        - Position 200: "Contact RAZAFY at..."
```

### Search Results Variations
- **0 results** = Word/phrase not found
- **1 result** = Found once in the text
- **Multiple results** = Found in multiple places

## Error Handling

The system gracefully handles:
- ✅ Empty search term → Returns no results
- ✅ Search term longer than text → Returns no results
- ✅ Text with special characters → Works fine
- ✅ Case-sensitive search → Treats "Dr" and "dr" differently

## Performance Characteristics

| Scenario | Speed |
|----------|-------|
| Search in 1KB text | Instant |
| Search in 1MB text | < 1 second |
| Search in 10MB text | < 5 seconds |

## How It Connects To Other Parts

→ **User searches** for patient name in web interface

→ **Search System** scans database contents

→ **Results** returned to display matching patients/doctors

→ **Selected result** can be opened to view full details

→ Used by other systems to verify data integrity (finding duplicates, etc.)

## Practical Examples in VOZONGO

**Example 1: Find Patient History**
```
Search: "RAKOTO" 
Finds:  Jean RAKOTO's record + all RAKOTO family members
```

**Example 2: Find All Urgent Cases**
```
Search: "URGENT"
Finds:  All patients classified as URGENT
```

**Example 3: Find Doctor Contact Info**
```
Search: "+261 34"
Finds:  All phone numbers (many doctors in Madagascar use this prefix)
```

**Example 4: Find PDF Reports Generated Today**
```
Search: "20260601" (date)
Finds:  All reports generated on June 1, 2026
```



