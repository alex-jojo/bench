---
name: state-prediction-r11-h11
description: |
  Skill: Toggle Track Between Inspection Pair Stations with Shared Reuse
---

### Skill: Toggle Track Between Inspection Pair Stations

**Supported Rules:**
- **K1 (AB):** Pressing toggles the AB track. If AB is present (direct), it is removed; if absent (disconnected), it is added. Observed in step 3 (AB removed) and step 5 (no change when AB was absent).
- **K2 (CD):** Pressing toggles the CD track. If CD is disconnected (e.g., step 2), it is added; if indirectly connected (via CE/DE), it is added to create a direct link. Observed in step 2 (CD added). Step 1 (DE added) may reflect an error or alternative logic not captured here.
- **K3 (BE):** Pressing toggles the BE track. If BE is present (direct), it is removed (step 4); if absent (disconnected), it is added (step 6). Step 6’s addition of AC instead of BE may indicate an inconsistency or secondary effect.

**Applicability:**
- The rule applies when the inspection pair (AB, CD, BE) is in a **disconnected** or **direct** state. Pressing the button adds/removes the track accordingly. **Indirect** states are not explicitly addressed in the evidence.

**Unresolved Cases:**
- Step 1 (K2 adds DE instead of CD) and step 6 (K3 adds AC instead of BE) suggest potential anomalies or untested scenarios. These cases are not ruled out but remain unexplained by the current evidence.

**Evidence:**
- **K1:** Step 3 (AB removed), Step 5 (no change when AB was absent).  
- **K2:** Step 2 (CD added when disconnected).  
- **K3:** Step 4 (BE removed when present), Step 6 (AC added, BE absent).  

**Workflow:**
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press for inspection pair | provides: toggle track presence between assigned stations]
3. Note: Specific anomalies (e.g., step 6 adding AC instead of BE) may require additional validation beyond the shared toggle logic.

**Conclusion:**  
Pressing a button toggles the track between its assigned inspection pair. Direct connections are removed, and disconnected pairs are linked. Unusual outcomes (e.g., adding non-inspection tracks) remain unexplained and require further testing.
