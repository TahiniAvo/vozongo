# EEG Analysis Module

## What It Does
This module creates fake brain signals (for testing) and analyzes them to detect abnormalities that might indicate a neurological problem.

## In Simple Terms
Think of it like a doctor listening to a patient's brain "singing" through an EEG machine. This module:
1. **Generates** a fake brain signal that simulates different patient conditions
2. **Analyzes** that signal to find unusual peaks and patterns
3. **Scores** the severity on a scale of 0-100

## Location
- **Folder:** `/modules/analyse_eeg/`
- **Main Files:**
  - `eeg_synthetique.py` - Creates fake brain signals
  - `segment_tree.py` - Analyzes the signals

## What's in There

### Generating Signals (`eeg_synthetique.py`)
Creates fake EEG signals with three different "profiles":

| Profile | What It Means | Signal Characteristics |
|---------|-------------|----------------------|
| **Stable** | Normal, healthy patient | Low activity, very little noise |
| **Moderate** | Patient with some issues | Medium activity with some spikes |
| **Urgent** | Patient needs immediate help | High activity with many strong spikes |

**Input Parameters:**
- Profile type (stable/moderate/urgent)
- Duration (in seconds)
- Sampling rate (how many measurements per second)

**Output:** A list of numbers representing brain activity over time

### Analyzing Signals (`segment_tree.py`)
Once you have a signal, this file analyzes it to find:
- The **highest peak** in the signal (biggest spike)
- The **average peak** values
- How much the peaks **vary**
- A final **severity score** (0-100)

Uses a data structure called a "Segment Tree" - an efficient way to quickly find the maximum values in different parts of the signal.

## How It's Used in the Pipeline
```
Generate EEG Signal (stable/moderate/urgent)
       ↓
Analyze Signal with Segment Tree
       ↓
Calculate Severity Score
       ↓
Pass score to Triage system for classification
```

## Example
A patient with "urgent" profile generates a signal with:
- 5 strong peaks throughout the recording
- A highest peak of 80 units
- An average peak of 50 units
- Final score: **75/100** → "URGENT - needs specialist within 48 hours"

## Technical Details (Simplified)
- **Segment Tree:** A binary tree structure that stores the maximum value in each segment of the signal, allowing fast lookups
- **Signal Components:** Combines different brain wave frequencies (delta, alpha, beta waves) with random noise
- **Scoring Formula:** Uses peak maximum (45%), average peaks (35%), and variation (20%) to calculate final score



