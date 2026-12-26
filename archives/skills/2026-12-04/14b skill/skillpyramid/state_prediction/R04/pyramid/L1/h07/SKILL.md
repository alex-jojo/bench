---
name: state-prediction-r04-h07
description: |
  Skill: Toggle Track Between Inspection Pair Stations using shared logic
---

### Skill: Toggle Track Between Inspection Pair Stations

**Observations from Trajectory H07:**
- **K2 (CD)** toggles the **CD** track:  
  - Step 3: CD is added (from absence to presence).  
  - Step 7: CD is removed (from presence to absence).  
- **K3 (BE)** toggles the **BE** track:  
  - Step 2: BE is removed (present → absent).  
  - Step 4: BE is added (absent → present).  
- **K1 (AB)** toggles the **AB** track:  
  - Step 7: AB is removed (present → absent).  

**Unresolved Case:**  
- **Step 1 (K2 pressed)**: The initial state includes **BD**, which is removed after pressing K2 (CD). This contradicts the expected behavior of toggling the **CD** track. This discrepancy remains unexplained and requires further data to resolve.  

**Applicability:**  
- The button press **always toggles the track between the two stations in the inspection pair** (e.g., K2 toggles CD, K3 toggles BE, K1 toggles AB).  
- Other tracks are unaffected unless explicitly modified by the same button press (e.g., BD in Step 1 is an unexplained exception).  

**Untested Possibility:**  
- The button may affect other tracks under specific conditions (e.g., if the inspection pair shares a station with another track). This is not ruled out by the evidence but lacks confirmation.  

**Workflow:**
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track based on pre-press relationship]
2. Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press.

**Verification:**
- Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press.

**Constraints / Guardrails:**
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE)
- Assumes the inspection pair relationship classification is accurate
- Does not account for conflicting behaviors observed in some trajectories
- Unresolved case: Step 1's removal of BD (not in the inspection pair) remains unexplained

**Output:**
Track between inspection pair is toggled based on pre-press relationship state
