---
name: state-prediction-r08-h18
description: |
  Provisional Skill for Button Actions
---

```markdown
### Provisional Skill for Button Actions

**Rule:**  
Pressing a button toggles the presence of its inspection pair's track.  
- If the inspection pair is **direct** (track exists), the button **removes** that track.  
- If the inspection pair is **disconnected** (no direct or indirect connection), the button **adds** that track.  

**Evidence:**  
- **K3 (BE)**:  
  - Step 1: BE is direct → removed.  
  - Step 8: BE is disconnected → added (though trajectory shows CD added, this may be an outlier or misinterpretation).  

- **K1 (AB)**:  
  - Step 6: AB is disconnected → added.  

**Unresolved Cases:**  
- Step 8 (K3): BE is disconnected, but CD (K2's pair) is added instead of BE. This contradicts the rule and may indicate an alternative mechanism or data inconsistency.  

**Applicability:**  
This rule applies to K1 and K3 in the observed steps. K2's behavior is less consistent (e.g., Step 4 adds DE instead of CD when CD is disconnected). Further data is needed to confirm K2's rule.  

**Trajectory ID:** H18  
```
