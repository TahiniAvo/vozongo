# Geography & Routing Module

## What It Does
When a patient needs urgent or moderate care, this module finds the nearest neurologists. It calculates distances between cities using road networks and suggests the closest available specialists.

## In Simple Terms
Think of it like a GPS for finding doctors. When a patient in Fenerive-Est needs help, the system:
1. **Calculates** distances between cities using actual road networks
2. **Filters** for neurologists who are available right now
3. **Suggests** the closest ones first
4. **Shows the route** they'd need to take

## Location
- **Folder:** `/modules/geographie/`
- **Main File:** `dijkstra.py`

## Geography Data

### Map of Madagascar
The system has a built-in map showing which cities are connected and road distances:

| From | To | Distance (km) |
|------|----|----|
| Fenerive-Est | Toamasina | 103 |
| Toamasina | Moramanga | 254 |
| Moramanga | Antananarivo | 116 |
| Antananarivo | Antsirabe | 169 |
| Antananarivo | Mahajanga | 571 |
| Antsirabe | Fianarantsoa | 240 |

**Connected Cities:** Fenerive-Est, Toamasina, Moramanga, Antananarivo, Antsirabe, Fianarantsoa, Antsiranana, Ambilobe, Mahajanga

### Available Neurologists
The system knows about these specialists and their availability:

| Doctor | City | Status |
|--------|------|--------|
| Dr RAZAFY Noro | Antananarivo | Available |
| Dr RABE Hery | Toamasina | Available |
| Dr ANDRIAMASY Lova | Fianarantsoa | Unavailable |
| Dr RAKOTO Jean | Mahajanga | Available |

## How It Works

### Dijkstra Algorithm
This is an efficient method to find shortest routes:
- **Input:** Starting city and a road network
- **Process:** Checks each city, always choosing the closest unvisited one next
- **Output:** Shortest distance to all reachable cities and the path to get there

### Finding Neurologists (`suggerer_neurologues()` function)

**Input:**
- Patient's city
- Maximum search radius (default 900 km)

**Process:**
1. Calculate shortest routes from patient's city to all other cities
2. Filter neurologists who are available
3. Filter neurologists within search radius
4. Calculate actual distance to each
5. Sort by distance (closest first)

**Output:** List of neurologists with:
- Name
- City
- Distance (km)
- Contact information
- Route/path to reach them

## Example Scenario

**Patient situation:**
- Name: Jean RAKOTO
- Location: Fenerive-Est
- Analysis score: 78 (URGENT)

**System does:**
```
1. Calculate routes from Fenerive-Est:
   - Toamasina: 103 km
   - Moramanga: 103 + 254 = 357 km
   - Antananarivo: 357 + 116 = 473 km
   - Mahajanga: 473 + 571 = 1044 km (OUTSIDE 900 km radius)
   - Other cities: Too far or unreachable

2. Check available neurologists:
   - Dr RABE Hery (Toamasina): 103 km ✓
   - Dr RAZAFY Noro (Antananarivo): 473 km ✓
   - Dr ANDRIAMASY Lova (Fianarantsoa): Unavailable ✗
   - Dr RAKOTO Jean (Mahajanga): 1044 km (too far) ✗

3. Sort by distance:
   1. Dr RABE Hery - 103 km - Route: Fenerive-Est → Toamasina
   2. Dr RAZAFY Noro - 473 km - Route: Fenerive-Est → Toamasina → Moramanga → Antananarivo

4. Show first 2 nearest doctors
```

## Key Functions

### `dijkstra(graphe, depart)`
Calculates shortest distances from a starting city
- Returns distances and how to rebuild the path

### `reconstruire_chemin(predecesseurs, depart, arrivee)`
Creates the step-by-step directions
- Returns list of cities to drive through

### `suggerer_neurologues(ville_depart, neurologues, rayon_km, graphe)`
Main function that brings it all together
- Finds and ranks nearby available neurologists

## Integration with Other Modules

```
Triage determines patient is URGENT/MODERATE
         ↓
Patient's city is known
         ↓
Geography.suggerer_neurologues(patient_city)
         ↓
Returns sorted list of nearby doctors
         ↓
Display on map or in PDF report
         ↓
Patient or doctor gets contact info
```

## Limitations & Notes
- Only works for cities on the pre-defined road network
- Assumes roads are always passable (no weather, accidents, etc.)
- Distance is by road, not straight-line
- Doctors flagged as unavailable won't be suggested
- Search radius prevents suggesting extremely far doctors



