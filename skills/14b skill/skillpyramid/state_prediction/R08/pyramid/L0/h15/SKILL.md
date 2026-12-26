---
name: state-prediction-r08-h15
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules from Trajectory H15:**

1. **K3 (BE) Button Behavior:**
   - **When BE is disconnected (no route between B and E):**  
     Pressing K3 removes a track **not connected to B or E** (e.g., AD in step 1 of H15).
   - **When BE is indirectly connected (e.g., B-D-E):**  
     Pressing K3 adds **CD**, which connects C and D, facilitating future connections (e.g., step 3 of H15).

2. **K2 (CD) Button Behavior:**
   - **When CD is disconnected (no route between C and D):**  
     Pressing K2 adds **DE**, connecting D to E (step 2 of H15).
   - **When CD is directly connected (CD present):**  
     Pressing K2 adds **AC**, a goal-relevant track (step 4 of H15).

**Unresolved Cases:**
- No evidence yet confirms whether these rules apply universally (e.g., if K3 removes different tracks when BE is disconnected in other contexts).
- The choice of specific tracks to add/remove (e.g., CD, DE, AC) may depend on the current map state, not just the inspection pair’s relationship.

**Trajectory Evidence:**
- **H15** demonstrates these rules in steps 1–4, achieving the goal by iteratively removing irrelevant tracks and adding goal-specific connections.
