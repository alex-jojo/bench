---
name: state-prediction-r11-h06
description: |
  Provisional Skill for Trajectory H06
---

### Provisional Skill for Trajectory H06

**Supported Rules:**
- **K1 (AB):**
  - **Direct (AB exists):** Removes AB.  
    *Evidence:* Step 1 (before: AB present → after: AB removed).
  - **Indirect (AB connected via other stations):** Adds BE.  
    *Evidence:* Step 2 (before: AB disconnected but connected via A-D-C-B → after: BE added).

- **K2 (CD):**
  - **Direct (CD exists):** Removes AD.  
    *Evidence:* Step 3 (before: CD present → after: AD removed).
  - **Disconnected (CD not present):** Adds DE.  
    *Evidence:* Step 5 (before: CD disconnected → after: DE added).  
    *Unresolved:* Step 7 (CD disconnected → added CD instead of DE). Contradicts the above rule.

- **K3 (BE):**
  - **Direct (BE exists):** Adds AC.  
    *Evidence:* Step 6 (before: BE present → after: AC added).

**Unresolved Cases:**
- K2's behavior when CD is disconnected is inconsistent (added DE in step 5, CD in step 7).  
- No evidence for K2's action when CD is indirect (never observed).  
- No evidence for K3's action when BE is indirect or disconnected.  

**Applicability:**  
Rules are derived from observed transitions in H06. Apply K1/K2/K3 based on the relationship of their inspection pairs (AB, CD, BE) before the press. Unresolved cases require further data.
