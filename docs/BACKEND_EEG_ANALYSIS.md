# EEG Analysis Functionality

## What It Does
This part of the system creates and analyzes brain wave signals (EEG - electroencephalogram). It generates fake brain wave data for testing and then checks that data to find patterns and calculate a severity score.

## Simple Explanation
Imagine a doctor needs to check a patient's brain waves but doesn't have a real patient available for testing. This system creates realistic fake brain waves instead. Then it scans through those waves looking for unusual spikes or patterns - kind of like reading a heart monitor to see if someone's heartbeat is normal or irregular.

The system assigns a score from 0 to 100:
- **Lower scores (0-35)** = Brain waves look stable and calm
- **Middle scores (35-65)** = Some concerning activity but not urgent
- **Higher scores (65-100)** = Significant concerning activity that needs immediate attention

## Three Types of Synthetic Signals

### 1. **STABLE Profile**
- Calm, regular brain wave patterns
- Very little unusual activity
- Typically produces low scores (0-35)
- **Real-world use:** A healthy person at rest

### 2. **MODÉRÉ (Moderate) Profile**
- Some abnormal spikes mixed with normal patterns
- Medium level of concern
- Typically produces medium scores (35-65)
- **Real-world use:** A person with some neurological concerns that need monitoring

### 3. **URGENT Profile**
- Frequent large spikes and abnormal patterns
- High level of concern
- Typically produces high scores (65-100)
- **Real-world use:** A person with acute neurological symptoms

## Analysis Method
The system uses a **Segment Tree** data structure to quickly find the highest peaks (spikes) in the signal. It:
1. Breaks the signal into small time windows
2. Finds the highest spike in each window
3. Calculates statistics on all the spikes
4. Combines these into a final severity score

## Where Is The Code?

**Main Files:**
- 📁 **Folder:** `/c/esmia/vozongo_2035/modules/analyse_eeg/`
- 📄 **File 1 - Generate signals:** `eeg_synthetique.py` - Creates the fake brain wave data
- 📄 **File 2 - Analyze signals:** `segment_tree.py` - Scans the signals and calculates the score

**Web Interface:**
- 📁 **Folder:** `/c/esmia/vozongo_2035/app/web/`
- 📄 **File:** `script.js` - JavaScript version of the analysis for the web browser

## How It Connects To Other Parts
→ The brain wave analysis creates a **score** that gets sent to the **Triage system** to categorize how urgent the patient is

→ That urgency category is then used to decide whether to find nearby doctors

→ Everything is combined into a final PDF report



