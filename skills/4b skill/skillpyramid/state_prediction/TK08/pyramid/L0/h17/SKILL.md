---
name: state-prediction-tk08-h17
description: |
  Skill Output
---

```markdown
### Skill Output

**Supported Rules:**
- **V1 (LOW):** Delta [0, -1, 0, +1] (observed in step 1 of H17: A=4 < B=6 → LOW)
- **V1 (EQUAL):** Delta [0, 0, 0, 0] (observed in step 4 of H17: A=3 = B=3 → EQUAL)
- **V3 (HIGH):** Delta [-1, 0, 0, -1] (observed in steps 2 and 5 of H17: C=8 > D=5 → HIGH)
- **V2 (HIGH):** Delta [0, -1, 0, 0] (observed in step 3 of H17: B=5 < C=8 → HIGH)

**Unresolved Cases:**
- **V1 (HIGH):** No evidence (A > B not tested in H17)
- **V3 (LOW):** No evidence (C < D not tested in H17)
- **V2 (LOW):** No evidence (B < C not tested in H17)

**Trajectory:** H17  
**Observations:**  
- Steps 1, 2, 3, 4, 5 confirm rules for V1 (LOW, EQUAL), V3 (HIGH), and V2 (HIGH).  
- No data for HIGH cases of V1, LOW cases of V3, or LOW cases of V2.  
- All deltas applied simultaneously, with max(0, before[i] + delta[i]) for tank levels.  
- Unresolved cases require further testing to infer rules.
```
