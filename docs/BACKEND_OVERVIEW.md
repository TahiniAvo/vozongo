# VOZONGO 2035 - Backend Functionality Overview

This document summarizes what each part of the backend does in simple terms.

## Quick Summary

VOZONGO 2035 is a system that helps doctors in Madagascar quickly decide which patients need urgent neurological care. It analyzes patient brain signals, rates how urgent the case is, finds nearby neurologists, and creates reports.

---

## Modules Organization

The backend is organized into 7 main modules, each handling a different task:

1. **EEG Analysis** - Analyzes brain activity
2. **Database** - Stores patient information
3. **Triage** - Ranks patients by urgency
4. **Geography** - Finds nearby specialists
5. **Search** - Finds text in documents
6. **Synchronization** - Syncs data with a remote server
7. **Export** - Creates PDF reports

---

**See individual module documentation for detailed information:**
- [EEG Analysis](./01-EEG_ANALYSIS.md)
- [Database](./02-DATABASE.md)
- [Triage System](./03-TRIAGE.md)
- [Geography & Routing](./04-GEOGRAPHY.md)
- [Search](./05-SEARCH.md)
- [Synchronization](./06-SYNCHRONIZATION.md)
- [PDF Export](./07-EXPORT.md)



