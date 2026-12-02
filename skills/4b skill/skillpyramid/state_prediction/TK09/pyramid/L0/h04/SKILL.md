---
name: state-prediction-tk09-h04
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A, B):** When **A < B** (LOW), **B decreases by 1**.  
- **V2 (B, C):** When **B > C** (HIGH), **B increases by 1** and **C decreases by 1**.  
- **V3 (C, D):** When **C < D** (LOW), **D increases by 1**.  

**Applicability:**
- These rules are derived from the trajectory steps where valve effects are explicitly tied to tank comparisons.  
- For example, V1's effect on B when A < B is confirmed in the first step.  
- V2's effect on B and C when B > C is validated in steps 3 and 6 (with an unresolved inconsistency in step 6).  
- V3's effect on D when C < D is consistent across multiple steps.  

**Unresolved Cases:**
- In **step 6**, opening V2 (B=8, C=0) results in **D increasing by 1**, which contradicts the rule that V2 only affects B and C. This suggests either an error in the trajectory or an unaccounted rule.  

**Conclusion:**
The rules above are supported by the trajectory, but the inconsistency in step 6 highlights an unresolved ambiguity. Future steps must verify whether the effect of V2 on D is a mistake or a missing rule.  
```
