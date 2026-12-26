---
name: state-prediction-r08-h14
description: |
  Provisional Skill for Instance H14
---

### Provisional Skill for Instance H14

**Observed Rules:**
- **K3 (BE)**:  
  - If **BE is direct** (e.g., step 2), pressing K3 **removes BE**.  
  - If **BE is indirect** (e.g., step 3), pressing K3 **adds CD**.  
- **K2 (CD)**:  
  - If **CD is indirect** (e.g., step 1), pressing K2 **removes BC**.  
  - If **CD is direct** (e.g., step 4), pressing K2 **adds AC**.  

**Supported Relationships:**  
- In **step 2**, K3 removes BE (direct) → confirms the rule for direct relationships.  
- In **step 3**, K3 adds CD (unrelated to BE) when BE is indirect → suggests an untested possibility (e.g., adding another track).  
- In **step 1**, K2 removes BC (part of the indirect CD path) → confirms removal of a connecting track.  
- In **step 4**, K2 adds AC (unrelated to CD) when CD is direct → another untested possibility.  

**Unresolved Cases:**  
- The edit targets (BC, CD, AC) are not strictly tied to the inspection pair’s track (e.g., K2 edits BC/AC, not CD).  
- No rule generalizes across all button presses (e.g., K3’s actions are inconsistent with K2’s).  

**Trajectory Evidence:**  
- **H14**: Steps 1–4 show that K2/K3 actions depend on the inspection pair’s relationship (direct/indirect) but may involve arbitrary track edits.  
- **Untested possibilities**: Adding/removing tracks unrelated to the inspection pair (e.g., K3 adding CD when BE is indirect).  

**Conclusion:**  
Apply button-specific rules based on the inspection pair’s relationship. For **K3**, remove the direct track (BE) or add an unrelated track (CD) when indirect. For **K2**, remove a connecting track (BC) or add an unrelated track (AC) depending on CD’s state. Further data is needed to confirm consistency.
