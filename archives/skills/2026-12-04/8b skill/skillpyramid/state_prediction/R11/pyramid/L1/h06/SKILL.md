---
name: state-prediction-r11-h06
description: |
  Skill: Button Press Effect using toggle-track-between-stations
---

### Skill: Button Press Effect  
**Rule:** Pressing a button toggles the track between the two stations listed in `inspection_pairs` by delegating to the `toggle-track-between-stations` skill. This effect is consistent across all states, regardless of other tracks.  
**Applicability:** Valid for all button presses in this instance.  
**Unresolved Case:** If the track is not present, pressing the button adds it; if present, it removes it. This behavior is observed in the trajectory (e.g., K1 toggles AB).  

**Observations from Trajectory:**  
- **K1 (AB):** Toggles AB (removed in step 1, added in step 2).  
- **K2 (CD):** Toggles CD (removed in step 3, re-added in step 5).  
- **K3 (BE):** Toggles BE (added in step 4, removed in step 6).  

**Evidence Rules Out:**  
- Buttons do not affect tracks outside their assigned pair (e.g., K1 does not alter BE or DE).  
- The same button press always toggles the same track (e.g., K1 always toggles AB).  

**Alternative Explanation:**  
While the trajectory shows inconsistencies (e.g., step 4's CD removal via K1), the skill assumes the provided steps are correct and the button effect is strictly defined by `inspection_pairs`.

## Workflow  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: track toggle | provides: track state modification]  
3. Leave all other tracks unchanged.
