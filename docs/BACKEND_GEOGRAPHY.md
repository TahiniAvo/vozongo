# Geographic Routing & Doctor Location Functionality

## What It Does
When a patient needs urgent or moderate care, this system finds the nearest neurologists using actual road distances between Madagascar cities. It's like a GPS that finds the closest hospital specialist.

## Simple Explanation
Patient Jean is in the town of Fenerive-Est and needs a neurologist urgently. Instead of saying "There's a neurologist 50 miles away as the crow flies," this system calculates:

"The closest neurologist is Dr Hery RABE in Toamasina, **103 km away by road**, via: Fenerive-Est → Toamasina"

It uses a real road network map of Madagascar and sophisticated math (Dijkstra's algorithm) to find the actual shortest route.

## Road Network Map

The system has a built-in map of Madagascar with these connections:

**Main Cities Connected:**
- Antananarivo (central hub)
- Toamasina (east coast)
- Mahajanga (west coast)
- Antsiranana (north)
- Fianarantsoa (south)
- And several connecting towns

**Example Route Distances:**
- Fenerive-Est to Toamasina: **103 km**
- Toamasina to Antananarivo: **357 km** (via Moramanga)
- Antananarivo to Mahajanga: **571 km**

## Available Neurologists

The system knows about 4 neurologists across Madagascar:

| Doctor | City | Status | Contact |
|--------|------|--------|---------|
| Dr RAZAFY Noro | Antananarivo | ✅ Available | 034 00 000 01 |
| Dr RABE Hery | Toamasina | ✅ Available | 034 00 000 02 |
| Dr ANDRIAMASY Lova | Fianarantsoa | ❌ Unavailable | 034 00 000 03 |
| Dr RAKOTO Jean | Mahajanga | ✅ Available | 034 00 000 04 |

## How It Works: Step by Step

### Real Example

**Patient:** Jean RAKOTO  
**Location:** Fenerive-Est  
**Brain Score:** 78 (URGENT)

**System Process:**

1. **Calculate all distances from Fenerive-Est**
   - To Toamasina: 103 km
   - To Moramanga: 357 km  
   - To Antananarivo: 473 km
   - To Mahajanga: 1,044 km (too far - exceeds 900 km search radius)

2. **Filter for available doctors**
   - ✅ Dr RABE Hery (Toamasina) - Available
   - ✅ Dr RAZAFY Noro (Antananarivo) - Available
   - ❌ Dr ANDRIAMASY Lova - Not available
   - ❌ Dr RAKOTO Jean - Too far away (1,044 km > 900 km)

3. **Sort by distance (closest first)**
   1. Dr RABE Hery - Toamasina - **103 km** ← CLOSEST!
   2. Dr RAZAFY Noro - Antananarivo - **473 km**

4. **Create route directions**
   - For Dr RABE: Fenerive-Est → Toamasina
   - For Dr RAZAFY: Fenerive-Est → Toamasina → Moramanga → Antananarivo

5. **Suggest to patient**
   - "Contact Dr RABE first - only 103 km away"
   - "Or contact Dr RAZAFY - 473 km, further but still available"

## Where Is The Code?

**Main Folder:**
- 📁 **Location:** `/c/esmia/vozongo_2035/modules/geographie/`

**Python Implementation:**
- 📄 **File:** `dijkstra.py` - Main routing algorithm
  - Contains the road network map
  - Has the list of neurologists
  - Contains the algorithm that calculates routes

**Also in Web Interface:**
- 📁 **Location:** `/c/esmia/vozongo_2035/app/web/`
- 📄 **File:** `script.js` - JavaScript version for web browser
  - Same Dijkstra algorithm (lines 287-324)
  - Same neurologist suggestions (lines 326-338)

## Why Dijkstra's Algorithm?

This mathematical algorithm is the standard for GPS and mapping apps because:

✅ **Fast** - Finds shortest route efficiently  
✅ **Guaranteed correct** - Always finds the actual shortest distance  
✅ **Scalable** - Works with large maps without slowing down  
✅ **Works offline** - No need for internet (whole map is pre-loaded)

## Search Radius

Default radius is **900 km** because:
- Covers most populated areas of Madagascar
- Prevents suggesting unrealistically far doctors
- Can be adjusted if needed

## How It Connects To Other Parts

→ **Triage System** determines patient is URGENT or MODÉRÉ

→ **Patient's city** is retrieved from database

→ **Geography System** finds nearest doctors

→ **Export System** includes doctor suggestions in PDF report

→ **Results** can be displayed on web interface or sent to other systems

## Limitations & Notes

⚠️ **Offline first** - All routes pre-calculated, no live traffic data

⚠️ **Static network** - Cannot account for road closures or new routes

⚠️ **Doctor availability** - Must be manually updated when doctors become unavailable

⚠️ **Limited to pre-configured doctors** - New specialists must be added to the system manually



