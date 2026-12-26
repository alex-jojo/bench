---
name: state-prediction-r11-h09
description: |
  Skill for Trajectory H09
---

### Skill for Trajectory H09

**Supported Rules:**
1. **K2 (CD):**  
   - *When the relationship between C and D is disconnected*, the button press **adds CD**.  
   - **Evidence:** Step 2 (before: no CD, after: CD added).  

2. **K1 (AB):**  
   - *When the relationship between A and B is direct (track AB exists)*, the button press **removes AB**.  
     - **Evidence:** Step 4 (before: AB present, after: AB removed).  
   - *When the relationship between A and B is indirect (connected via other stations)*, the button press **adds BE**.  
     - **Evidence:** Step 5 (before: A and B disconnected, after: BE added).  

**Unresolved Cases:**  
- **K3 (BE):**  
  - *When the relationship between B and E is indirect* (step 1: B-C-E path), the button press **removes CE** (a track connected to E).  
  - *When the relationship is disconnected* (step 3: B and E unconnected), the button press **adds AE** (a track connected to E).  
  - *When the relationship is direct* (step 6: BE exists), the button press **adds AC** (a track connected to A).  
  - **Unclear pattern:** The edit targets tracks connected to **E** (steps 1, 3) or **A** (step 6), but the rule is not consistently tied to the inspection pair (BE) or the relationship type.  

**Conclusion:**  
The skill is to **add CD when C-D is disconnected (K2)** and **toggle AB/BE based on A-B’s relationship (K1)**. The K3 behavior remains untested due to inconsistent edits and lack of generalizable rules.  

```markdown
### Skill Summary
- **K2 (CD):** Add CD when C-D is disconnected (trajectory H09, step 2).
- **K1 (AB):** Remove AB if A-B is direct (step 4); add BE if A-B is indirect (step 5).
- **K3 (BE):** Unresolved; edits vary (remove CE, add AE, add AC) depending on B-E’s relationship (steps 1, 3, 6).
```
