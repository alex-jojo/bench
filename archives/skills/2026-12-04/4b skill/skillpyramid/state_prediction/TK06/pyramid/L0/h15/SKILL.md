---
name: state-prediction-tk06-h15
description: |
  Skill: Valve-Driven Tank Level Adjustments
---

```markdown
### Skill: Valve-Driven Tank Level Adjustments

**Rules:**
1. **V1 (A & B):**  
   - If **A > B (HIGH)**: A decreases by 1, B remains unchanged.  
   - If **A < B (LOW)**: A increases by 1, B remains unchanged.  
   - If **EQUAL**: No change.  

2. **V2 (B & C):**  
   - If **B > C (HIGH)**: C increases by 1, B remains unchanged.  
   - If **B < C (LOW)**: C decreases by 1, B remains unchanged.  
   - If **EQUAL**: No change.  

3. **V3 (C & D):**  
   - If **C > D (HIGH)**: C decreases by 1, D increases by 1.  
   - If **C < D (LOW)**: C increases by 1, D decreases by 1.  
   - If **EQUAL**: No change.  

**Applicability:**  
- Observed in **H15** trajectory:  
  - **V1** steps (5, 7): A decreases by 1 when A > B.  
  - **V2** steps (3, 4, 8): C increases by 1 when B > C.  
  - **V3** steps (1, 6): C/D adjustments align with HIGH comparison.  

**Unresolved Cases:**  
- **V3** step 2 (before [10,10,8,9], after [10,11,8,8]): C=8 < D=9 (LOW), but C/D remain unchanged. This contradicts the expected **C+1, D-1** rule.  
- **V2** step 8 (before [8,12,10,6], after [8,12,10,6]): B=12 > C=10 (HIGH), but C remains unchanged. This contradicts the expected **C+1** rule.  

**Conclusion:**  
The trajectory supports the rules for V1 and V2 but contains inconsistencies for V3 and V2 in specific cases. These anomalies may stem from budget constraints or unaccounted edge cases (e.g., tank levels reaching zero). Further data is needed to resolve these discrepancies.
```
