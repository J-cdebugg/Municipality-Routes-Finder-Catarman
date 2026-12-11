# Sources and map-data notes

This project distinguishes source facts from modeling decisions. No source listed below is claimed to be a complete, current road-navigation database.

## 1. Primary street-name and street-extent reference — Bureau of Internal Revenue

**BIR Department Order No. 053-2024, Revised Schedule of Recommended Zonal Values, RDO No. 85 – Catarman, Northern Samar** (issued June 6, 2024).

Official BIR PDF:
<https://bir-cdn.bir.gov.ph/BIR/pdf/rdo%20no.%2085%20-%20catarman%20%28website%29.pdf>

Relevant places in the PDF:

- **PDF page 3:** Catarman / `POBLACION*` section. It lists, among others, `J. LAUREL` with vicinity `JACINTO - MABINI` and `OSMENA ST` with vicinity `E. JACINTO - J. P. RIZAL`.
- **PDF page 5:** `ACACIA` section. It lists `BONIFACIO ST.` (Roxas Street–M.L. Quezon Street), `ANUNCIACION ST.` (Roxas Street–J.P. Laurel Street), `J.P. RIZAL ST.` (Roxas Street–M.L. Quezon Street), `E.T. BALITE ST.` (Roxas Street–M.L. Quezon Street), `MABINI ST.` (Roxas Street–J.P. Laurel Street), `ROXAS ST.` (Bonifacio Street–Mabini Street), `J.P. LAUREL ST.` (Bonifacio Street–Mabini Street), `OSMEÑA ST.` (Bonifacio Street–J.P. Rizal Street), and `M.L. QUEZON ST.` (Bonifacio Street–Balite Street).
- **PDF page 2:** Defines `VICINITY` broadly as an area, locality, neighborhood, or district about, near, adjacent, proximate, or contiguous to a street. The schedule is for zonal-value/tax purposes—not a road survey.

The graph uses the listed street ranges to choose a manageable set of intersection nodes and road-segment edges. Crossings between the named corridors are a **modeling inference** supported by the street-range descriptions and checked visually against the Google Maps screenshots supplied by the student. The BIR table does not provide GPS coordinates or turn-by-turn geometry.

### Important `POBLACION*` note

The BIR PDF footnote says there is no barangay named exactly `Poblacion` in the official list of barangays. The graph therefore uses `POBLACION*` only as the BIR schedule's section label, not as the name of an official barangay. The municipality's official About page separately describes 15 barangays as being in the poblacion area.

## 2. Official municipal context — Municipality of Catarman

**Municipality of Catarman, About the Municipality**:
<https://catarman.gov.ph/about>

The page identifies Catarman as the municipality in Northern Samar and describes the municipal center, its surrounding municipalities, and the barangay/urban-area context. It is used to identify the municipality and study-area context, not to infer individual graph edges.

## 3. Official wider-area map cross-check — DepEd Northern Samar

**Schools Division of Northern Samar, Division Memorandum No. 457, s. 2026**, dated October 21, 2026, with a Catarman parade-route map enclosure:
<https://northernsamar.deped.gov.ph/wp-content/uploads/2026/11/DM_457_s_2026.pdf>

The enclosure labels central Catarman roads and landmarks, including Catarman–Laoang Road, Magsaysay Street, E. Magsaysay Street, Jacinto Street, Catarman Freedom Park, Catarman Cathedral, DepEd Northern Samar, the SPED Center, and Catarman I Central School. It is used as a wider-area cross-check; it is not the source for every edge in the selected 15-node subgraph.

## 4. Student-provided map references

The two Google Maps screenshots supplied in the conversation were visually checked for central Catarman street labels and the relative town-center context. They are not treated as complete map extracts or a substitute for a full road dataset.

## 5. What the sources do and do not establish

**Supported by the sources:** Catarman is the selected municipality; the listed street names and their vicinity/end-point descriptions appear in the BIR schedule; the official DepEd route map labels additional central-town streets and landmarks.

**Modeled by the project:** The exact 15 chosen intersection nodes, the adjacency list, two-way travel, equal edge costs, and the topological drawing.

**Not established by the sources:** Exact GPS coordinates, exact road-centerline geometry, current one-way rules, turn restrictions, closures, sidewalks, distances, or travel times. Do not present the app as live navigation.

## Citation notes

For a report or presentation, cite the BIR schedule as: Bureau of Internal Revenue, Department Order No. 053-2024, RDO No. 85 Catarman, Northern Samar, PDF pp. 2–5 (2024). Cite the wider-area map as: Schools Division of Northern Samar, Division Memorandum No. 457, s. 2026, map enclosure (October 21, 2026). Cite the municipal context as: Municipality of Catarman, “About the Municipality.”
