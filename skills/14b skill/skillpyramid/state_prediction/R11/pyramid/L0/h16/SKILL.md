---
name: state-prediction-r11-h16
description: |
  Skill for Instance H16
---

### Skill for Instance H16

**Supported Rules:**

- **K1 (AB):**
  - **If relationship is direct (AB exists):** Remove AB.  
    *Evidence:* Step 2 (H16): AB was present, and pressing K1 removed it.
  - **If relationship is indirect (AB not present but connected via E-D-B):** Add BE.  
    *Evidence:* Step 3 (H16): AB was disconnected (but A-B connected via E-D-B), and pressing K1 added BE.

- **K2 (CD):**
  - **If relationship is disconnected (CD not present):** Add CD.  
    *Evidence:* Step 1 (H16): CD was absent, and pressing K2 added it.

- **K3 (BE):**
  - **If relationship is direct (BE exists):** Add AC.  
    *Evidence:* Step 4 (H16): BE was present, and pressing K3 added AC (a goal track).

**Applicability:**
- These rules apply to the inspection pairs and relationships observed in H16. The edits target specific tracks (AB, CD, BE, or AC) based on the inspection pair's state (direct/indirect/disconnected).

**Unresolved Cases:**
- **K3's edit (adding AC):** The reasoning for adding AC when BE is direct is unclear. It may relate to the goal state, but this is untested in other scenarios.  
- **K1's indirect edit (adding BE):** Why BE and not another track (e.g., AE or AD) is not determined from this trajectory alone.

**Citations:**
- Step 1 (H16): K2 added CD when CD was disconnected.
- Step 2 (H16): K1 removed AB when AB was direct.
- Step 3 (H16): K1 added BE when AB was indirect.
- Step 4 (H16): K3 added AC when BE was direct.
