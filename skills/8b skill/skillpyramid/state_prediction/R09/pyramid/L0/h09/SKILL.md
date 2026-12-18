---
name: state-prediction-r09-h09
description: |
  Skill: Button Edit Rules Based on Pre-Press Relationship
---

### Skill: Button Edit Rules Based on Pre-Press Relationship

**Supported Rules:**
- **K1 (AB):**  
  - **If relationship is disconnected** (before press), **remove AE**.  
  - **If relationship is direct** (before press), **add AB**.  
- **K2 (CD):**  
  - **If relationship is disconnected** (before press), **add AC or BD** depending on context.  
  - **If relationship is indirect** (before press), **add CD**.  
- **K3 (BE):**  
  - **If relationship is disconnected** (before press), **add BE**.  
  - **If relationship is direct** (before press), **remove BC**.  

**Applicability:**  
These rules are derived from the trajectory **H09**, where button presses modify tracks based on pre-press relationships. For example:  
- **K1** removes **AE** when **AB** is disconnected (initial state).  
- **K3** adds **BE** when **BE** is disconnected (step 2).  
- **K2** adds **AC** (step 3) and **BD** (step 5) when **CD** is disconnected.  

**Unresolved Cases:**  
- **K2**'s edit (adding AC or BD) depends on contextual factors (e.g., existing tracks), not solely the relationship.  
- **K3**'s removal of **BC** (step 4) occurs when **BE** is direct, but this may depend on other tracks (e.g., **BC** being redundant).  

**Evidence:**  
- Trajectory **H09** confirms that edits are tied to pre-press relationships, not inspection pairs.  
- Failed episodes (if present) would further clarify edge cases.  

**Conclusion:**  
The skill relies on mapping pre-press relationships to specific edits, with **K1**, **K2**, and **K3** having distinct patterns. However, **K2**'s behavior remains partially ambiguous without additional data.
