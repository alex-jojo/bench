---
name: state-prediction-tk11-h12
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules (from trajectory H12):**
1. **V1 (A-B):**  
   - If **A > B** (HIGH), **B +1**.  
   - *Untested:* A = B, A < B.

2. **V2 (B-C):**  
   - If **B = C** (EQUAL), **A +1, B -1, D +1**.  
   - If **B > C** (HIGH), **D -1**.  
   - *Untested:* B < C (LOW).

3. **V3 (C-D):**  
   - If **C < D** (LOW), **B +1**.  
   - *Untested:* C = D, C > D.

**Unresolved Cases:**  
- No evidence for V1 when A = B or A < B.  
- No evidence for V2 when B < C.  
- No evidence for V3 when C = D or C > D.  

**Applicability:**  
- Only the tested comparison cases (EQUAL for V2, HIGH for V1/V2, LOW for V3) are confirmed.  
- Other scenarios remain untested and may follow different rules.  
```
