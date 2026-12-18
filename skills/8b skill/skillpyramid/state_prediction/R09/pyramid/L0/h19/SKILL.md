---
name: state-prediction-r09-h19
description: |
  Skill: Button Press Effects Based on Pre-Press Relationships
---

### Skill: Button Press Effects Based on Pre-Press Relationships

**Rules:**
- **K1 (AB):** Toggles the presence of track **DE**.  
  - If **AB** is present (direct), pressing K1 **adds DE**.  
  - If **AB** is absent, pressing K1 **removes DE**.  
- **K2 (CD):** Toggles the presence of track **CD**.  
  - If **CD** is present (direct), pressing K2 **removes CD**.  
  - If **CD** is absent, pressing K2 **adds CD**.  
- **K3 (BE):** Toggles the presence of track **AD** or **BE** depending on the state:  
  - If **BE** is absent (disconnected), pressing K3 **removes AD**.  
  - If **BE** is present (direct), pressing K3 **removes BE**.  
  - If **BE** is absent and **AD** is present, pressing K3 **adds BE**.  

**Applicability:**  
- The relationship (direct/indirect/disconnected) between the inspection pair’s stations **before** the press determines the edit’s target track.  
- For **K3**, the edit depends on whether the inspection pair (BE) is connected or not, and the presence of **AD**.  

**Unresolved Cases:**  
- **K1**’s effect on **DE** is not tied to the inspection pair (AB), suggesting an untested rule.  
- **K3**’s dual behavior (removing AD or BE) may depend on additional state factors not explicitly defined.  

**Evidence from Trajectory H19:**  
- **K1 (AB)**: Pre-press relationship **direct** (AB exists) → added **DE**.  
- **K2 (CD)**: Pre-press relationship **direct** (CD exists) → removed **CD**.  
- **K3 (BE)**: Pre-press relationship **disconnected** (BE absent) → removed **AD**.  
- **K3 (BE)**: Pre-press relationship **disconnected** (BE absent) → added **BE** (via indirect logic).  
- **K3 (BE)**: Pre-press relationship **direct** (BE exists) → removed **BE**.  
- **K2 (CD)**: Pre-press relationship **disconnected** (CD absent) → added **BD** (untested rule).  

This skill highlights how pre-press relationships guide edits, but some rules (e.g., K1, K3) remain ambiguous.
