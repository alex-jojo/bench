---
name: state-prediction-r03-h18
description: |
  Skill: Button K3 Toggles BE Track with Track Presence Check
---

### Skill: Button K3 Toggles BE Track with Track Presence Check  
**Applicability:** When the button K3 is pressed, it toggles the existence of the track BE. The relationship between stations B and E before the press is classified as **direct** if BE is present, **indirect** if BE is absent but connected via other tracks, or **disconnected** if no route exists. This skill delegates track presence analysis to the `track-presence-check` skill.

**Observed Effects:**  
- **Step 1:** Initial tracks include BE. Pressing K3 removes BE, making the relationship between B and E **disconnected**.  
- **Step 2:** Pressing K3 again adds BE back, restoring the **direct** relationship.  
- **Step 5:** Pressing K3 adds DE, suggesting the edit might target other tracks. However, this contradicts the initial rule that K3 toggles BE. The inconsistency implies **untested possibilities** (e.g., K3 might toggle other tracks in different states).  

**Unresolved Cases:**  
- The edit for K3 might vary depending on the map state, contradicting the rule that the same button and relationship always select the same edit.  
- The addition of DE in step 5 suggests an untested possibility that K3 could target other tracks, but this is not ruled out by the evidence.  

**Workflow Integration:**  
1. [reuse skill: track-presence-check | when: checking BE track presence | provides: direct/indirect/disconnected classification]  
2. Toggle the BE track based on the result of step 1.  
3. Reassess connectivity after the toggle.  

**Citation:** Trajectory H18, steps 1–5.
