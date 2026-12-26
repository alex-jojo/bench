---
name: state-prediction-r05-h11
description: |
  Provisional Skill for Button K2
---

### Provisional Skill for Button K2

**Rule:**  
When the inspection pair **CD** is in a **direct** relationship (i.e., a direct track exists between C and D), pressing **K2** removes the **CD** track.  

**Applicability:**  
- Supported by **trajectory H11, step 1**:  
  - Before: CD is present (direct).  
  - After pressing K2: CD is removed.  

**Unresolved Cases:**  
- If CD is **indirect** (connected via other stations) or **disconnected**, the effect of K2 is **untested** in this trajectory. The fourth step of H11 shows K2 adds **BC** when CD is indirectly connected (via E), but this is not sufficient to generalize a rule.  

**Observations:**  
- The same action (K2) can target different tracks depending on the relationship state, but the evidence here confirms only the **direct → removal of CD** case.  

**Caveat:**  
- A single example cannot establish an "always" rule. Other possibilities (e.g., adding tracks when indirect) remain unconfirmed.
