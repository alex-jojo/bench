---
name: state-prediction-tk03-h01
description: |
  **Skill: Valve-Driven Level Changes Based on Tank Comparisons**
---

```markdown
**Skill: Valve-Driven Level Changes Based on Tank Comparisons**  
**Rules:**  
1. **V1 (A and B):**  
   - If **A < B** (LOW), **B increases by 1**, **A remains unchanged**.  
   - *Untested*: If **A > B** (HIGH), changes not observed.  

2. **V2 (B and C):**  
   - If **B = C** (EQUAL), **B and C both decrease by 1**.  
   - If **B > C** (HIGH), **no change** (observed in step 3).  
   - If **B < C** (LOW), **B increases by 1**, **C decreases by 1** (untested).  

3. **V3 (C and D):**  
   - If **C = D** (EQUAL), **C decreases by 1**, **D remains unchanged**.  
   - If **C < D** (LOW), **C increases by 1**, **D remains unchanged** (observed in step 4).  
   - If **C > D** (HIGH), **C decreases by 1**, **D increases by 1** (untested).  

**Unverified Cases:**  
- V2 with **B < C** (LOW): Changes not observed.  
- V3 with **C > D** (HIGH): Changes not observed.  
- V1 with **A > B** (HIGH): Changes not observed.  

**Evidence:**  
- **Step 1 (V2, EQUAL):** B and C both decrease by 1.  
- **Step 2 (V3, EQUAL):** C decreases by 1, D stays same.  
- **Step 3 (V2, HIGH):** No change (B and C remain same).  
- **Step 4 (V3, LOW):** C increases by 1, D stays same.  
- **Step 5 (V1, LOW):** B increases by 1, A stays same.  

**Resolution:**  
The trajectory confirms rules for EQUAL and LOW comparisons for V2/V3 and LOW for V1. Untested cases (e.g., V2 HIGH, V3 HIGH, V1 HIGH) remain unresolved, requiring further data.  
```
