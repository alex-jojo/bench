---
name: state-prediction-tk11-h09
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules:**
1. **Valve V3 (C and D):**
   - If **EQUAL** (C = D): C increases by 1, D decreases by 1.
   - If **HIGH** (C > D): C decreases by 1, D remains unchanged.
   - If **LOW** (C < D): C increases by 1, D remains unchanged.

2. **Valve V2 (B and C):**
   - If **LOW** (B < C): B decreases by 1, C remains unchanged.
   - If **HIGH** (B > C): B increases by 1, C remains unchanged.
   - If **EQUAL** (B = C): B remains unchanged, C increases by 1.

**Applicability:**
- These rules are derived from observed steps in trajectory H09, where valve effects align with comparison outcomes.
- **Unresolved Cases:** 
  - Step 7 (V3 opened when C=5, D=7, LOW) shows no change, contradicting the "LOW" rule (C+1, D same). This may indicate an edge case (e.g., D at maximum) or data inconsistency.
  - Step 8 (V2 opened when B=1, C=5, LOW) results in D increasing by 1, which is not governed by V2's rules. This suggests an untested possibility of secondary effects or data error.

**Evidence:**
- Trajectory H09 confirms V3 and V2 effects for most comparisons, but exceptions exist, highlighting the need for further validation.
```
