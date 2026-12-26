---
name: state-prediction-r04-h10
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Supported Rules:**
- **K1 (AB):**  
  - If the relationship between A and B is *disconnected* (no direct track), pressing K1 **adds the AB track**.  
  - *Evidence:* Step 7 (trajectory H10) confirms this when AB was absent, and pressing K1 added it.  

- **K2 (CD):**  
  - If the relationship between C and D is *disconnected*, pressing K2 **adds the CD track**.  
  - *Evidence:* Step 5 (trajectory H10) confirms this when CD was absent, and pressing K2 added it.  

- **K3 (BE):**  
  - If the relationship between B and E is *direct* (track BE exists), pressing K3 **removes the BE track**.  
  - *Evidence:* Step 1 (trajectory H10) confirms this when BE was present, and pressing K3 removed it.  

**Unresolved Cases:**  
- **K3 (BE) when disconnected:**  
  - Pressing K3 when BE is disconnected (e.g., steps 4 and 6 in trajectory H10) resulted in adding tracks **DE** and **AC**, which are not the inspection pair (BE). These actions are not fully explained by the current rules and may depend on other factors (e.g., goal-relevant tracks).  

**Applicability:**  
- The rules for K1 and K2 are strongly supported by the trajectory. For K3, the direct-removal rule is confirmed, but the disconnected case requires further evidence to generalize.  

**Trajectory Reference:**  
- Trajectory H10, steps 1, 5, 7 (for K1 and K2), and steps 4–6 (for K3).
