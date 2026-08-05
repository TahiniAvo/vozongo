# Search Module

## What It Does
This module efficiently searches for text patterns in documents. For example, finding a doctor's name, patient ID, or symptom description in a large medical record.

## In Simple Terms
It's like the "Find" feature in a text document - you type what you're looking for and it tells you where it appears. But it's optimized to be really fast even in large texts.

## Location
- **Folder:** `/modules/recherche/`
- **Files:**
  - `boyer_moore.py` - Fast text search algorithm
  - `table_hachage.py` - Hash table for quick lookups
  - `trie.py` - Tree structure for pattern matching

## How It Works

### Boyer-Moore Search Algorithm

**What It Does:**
- Searches for a phrase (pattern) in a text
- Returns positions where the phrase is found
- Works backwards through text for efficiency

**Why It's Fast:**
- Normal search checks every position → O(n*m) time
- Boyer-Moore skips many positions → O(n/m) average time
- For short patterns in long texts, it's much faster

### Example

```
Text: "Dr RAZAFY Noro works at Hospital RAZAFY in Antananarivo"
Search for: "RAZAFY"

Normal approach:
  Position 0: "Dr" - no match
  Position 1: "RA" - no match
  Position 2: "AZ" - no match
  ... (and so on)

Boyer-Moore approach:
  Position 0: "Dr RAZAFY" - MATCH! (found at position 3)
  Skip ahead, find second match at position 43
  
Result: [3, 43]  (positions where "RAZAFY" appears)
```

## Functions

### `boyer_moore(texte, motif)`
Main search function

**Input:**
- Text to search in
- Pattern to find

**Output:**
- List of positions where pattern starts

**Example:**
```
texte = "Patient Jean Jean has name Jean"
motif = "Jean"

Result: [8, 13, 28]  
(Jean appears at positions 8, 13, and 28)
```

### `construire_table_mauvais_caractere(motif)`
Preprocessing step for Boyer-Moore

**What It Does:**
- Creates a lookup table for pattern characters
- Helps algorithm know how far to skip
- Used internally by boyer_moore()

**Example:**
```
motif = "CAT"
Table built:
  'C' → position 0
  'A' → position 1
  'T' → position 2
```

### `rechercher_boyer_moore(texte, motif)`
Alias/alternative name for boyer_moore()
- Same function, just different name
- Makes code more readable in some contexts

## Error Handling

| Error | When It Happens | What System Does |
|-------|-----------------|------------------|
| Null text or pattern | You don't provide them | Raises error |
| Empty pattern | Pattern = "" | Returns empty list |
| Pattern longer than text | Pattern is bigger than text | Returns empty list |
| Text not a string | Text is a number or object | Converts to string first |

## Use Cases in VOZONGO

1. **Finding Patient Records**
   - Search: "RAKOTO" in all patient data
   - Find all patients with last name RAKOTO

2. **Finding Doctor Availability**
   - Search: "Available" in neurologist list
   - Find only available doctors

3. **Searching Medical Notes**
   - Search: "Seizures" in patient observations
   - Find all cases mentioning seizures

4. **Extracting Information**
   - Search: "Score: " in analysis results
   - Extract all analysis scores

## Performance Notes

| Scenario | Time |
|----------|------|
| Small text (< 1000 chars) | Instant |
| Medium text (1K-1M chars) | < 1 second |
| Large text (> 1M chars) | < 5 seconds |

The larger the pattern, the faster Boyer-Moore works (compared to simple search).

## Code Location Details

**Main search algorithm:**
- File: `/modules/recherche/boyer_moore.py`
- Functions: `boyer_moore()`, `construire_table_mauvais_caractere()`

**Other search methods available but not heavily used:**
- Hash table version: `/modules/recherche/table_hachage.py`
- Tree/Trie version: `/modules/recherche/trie.py`

## Integration Example

```
User searches for: "Dr RAZAFY"
         ↓
Search module searches all doctor records
         ↓
boyer_moore() returns positions of matches
         ↓
System displays matching records:
   - Dr RAZAFY Noro (Antananarivo)
   - Dr RAZAFY from database
         ↓
User selects one to call
```



