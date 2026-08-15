# Data Synchronization Functionality

## What It Does
This system keeps the local clinic database in sync with a central remote server. It periodically updates the neurologist directory and sends usage statistics while protecting patient privacy.

## Simple Explanation
The VOZONGO system is designed to work offline (important for remote clinics in Madagascar with unreliable internet). But occasionally, when internet is available, this system:

1. **Receives** updated neurologist information from central server
2. **Sends** anonymous statistics (total cases seen, urgency breakdown)
3. **Tracks** when the last sync happened
4. **Alerts** if sync is too old (stale data)

It never sends patient names, personal details, or anything identifying.

## What Gets Synchronized

### Downloads FROM Central Server
- ✅ Updated neurologist list
- ✅ Doctor availability status (Who's available now?)
- ✅ New doctor contact information
- ✅ Geographic route updates (new roads, closed routes)

### Sends TO Central Server
- ✅ Anonymous statistics only
- ✅ Number of URGENT cases
- ✅ Number of MODÉRÉ cases
- ✅ Number of STABLE cases
- ❌ NO patient names
- ❌ NO personal medical details
- ❌ NO contact information

## Sync Workflow

```
Tuesday 10:00 AM - Clinic connects to internet
         ↓
Check if sync is needed (> 7 days old?)
         ↓
YES → Connect to central server
         ↓
Send: "We've seen 5 URGENT, 3 MODÉRÉ, 2 STABLE cases"
         ↓
Receive: Updated list of 4 neurologists and their availability
         ↓
Save sync timestamp: "2026-06-01 10:15"
         ↓
Save new neurologist data locally
         ↓
Display success message to clinic staff

No Internet Available:
         ↓
System displays: "Offline mode - using locally stored neurologist list"
         ↓
Continue working with last-known neurologist info
```

## Sync Status Tracking

The system keeps track of:
- **When was last sync** - Timestamp of most recent successful sync
- **Is sync up-to-date** - Yes if within 7 days, No if older
- **What data is synced** - Statistics and neurologist list
- **Sync history** - Previous sync attempts

## Privacy Protection

🔒 **What is NEVER sent:**
- Patient names
- Addresses or locations of patients
- Medical diagnoses or symptoms
- Patient ID numbers
- Doctor visit details

✅ **What IS sent (completely anonymous):**
- "We treated 5 cases with score > 65"
- "We treated 3 cases with score 35-65"
- "We treated 2 cases with score < 35"

This helps the central ministry understand disease patterns without compromising individual privacy.

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/synchronisation/`

**Main File:**
- 📄 **File:** `synchronisation_locale.py` - All sync functions

**Sync Data File:**
- 📄 **Location:** `/c/esmia/vozongo_2035/donnees/synchronisation_locale.json`

## How Sync Decisions Work

### Decision: Should We Sync Right Now?

The system checks:
- Is internet available? If NO → Skip sync, use local data
- Is last sync older than 7 days? If YES → Sync needed
- Is sync already in progress? If YES → Wait, don't sync twice

### Result of Sync Check
```
If sync fails (no internet):
  ✓ Local clinic keeps working
  ✓ Uses previously downloaded neurologist list
  ✓ Stores new cases locally
  ✓ Will sync when internet returns

If sync succeeds:
  ✓ Neurologist list updated
  ✓ Statistics sent to ministry
  ✓ Timestamp recorded
  ✓ Ready for next week's sync
```

## Data Stored During Sync

```json
{
  "derniere_synchronisation": "2026-06-01T10:15:30",
  "neurologues": [
    {
      "nom": "Dr RAZAFY Noro",
      "ville": "Antananarivo",
      "contact": "034 00 000 01",
      "disponible": true
    }
  ],
  "statistiques_envoyees": {
    "URGENT": 5,
    "MODÉRÉ": 3,
    "STABLE": 2
  }
}
```

## Offline-First Philosophy

VOZONGO is built with "offline-first" design:

🟢 **Online** - Syncs fresh data when available
🟢 **Offline** - Still fully functional with cached data
🟢 **Intermittent Connection** - Syncs when possible, works when it can't

This is crucial in Madagascar where internet is not guaranteed.

## How It Connects To Other Parts

→ **Patient cases** are stored locally in database

→ **Statistics Module** aggregates all cases by urgency level

→ **Synchronization** packages these stats anonymously

→ **Sync sends stats** to central server (only when internet available)

→ **Sync receives** updated neurologist info

→ **Geography System** uses updated neurologist data

→ **Updated info** stored in local database for next offline period

## Frequency & Timing

- **Default sync interval:** Every 7 days
- **Manual sync:** Can be triggered immediately if user requests
- **Retry on failure:** Attempts again at next scheduled time
- **Notification:** Staff see when sync last happened

## What if Sync is Delayed?

If a clinic loses internet for 2 weeks:
- ✅ System still works normally with old data
- ⚠️ Neurologist list might be slightly outdated
- ⚠️ Staff see warning: "Sync is 14 days old - may want to retry when online"
- ✅ All new patient data stored locally
- ✅ Statistics compiled and will send when connection returns



