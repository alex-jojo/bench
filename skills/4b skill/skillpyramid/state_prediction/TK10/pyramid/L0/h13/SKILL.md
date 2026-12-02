---
name: state-prediction-tk10-h13
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules:**
1. **V1 (A-B):** When comparison is **HIGH** (A > B), the four-tank change is **[+1, 0, -1, +1]**.  
   - Observed in steps 1 and 5 (before: [12,8,2,3] → after: [13,8,1,4]; before: [15,6,1,1] → after: [16,6,0,2]).  
   - **Conflict:** Step 6 (before: [16,6,0,2] → after: [17,6,0,3]) shows [ +1, 0, 0, +1 ] instead, suggesting inconsistency.  

2. **V2 (B-C):** When comparison is **HIGH** (B > C), the four-tank change is **[+1, -1, 0, -1]**.  
   - Observed in steps 2 and 4 (before: [13,8,1,4] → after: [14,7,1,3]; before: [14,7,1,2] → after: [15,6,1,1]).  

3. **V3 (C-D):** When comparison is **LOW** (C < D), the four-tank change is **[0, 0, 0, -1]**.  
   - Observed in step 3 (before: [14,7,1,3] → after: [14,7,1,2]).  

**Unresolved Cases:**  
- **V1's effect in step 6** (change: [ +1, 0, 0, +1 ]) contradicts the fixed rule for HIGH comparisons, suggesting either a data inconsistency or a rule exception.  
- **No evidence** for other comparison outcomes (EQUAL, LOW for V1/V2/V3).  

**Applicability:**  
- Rules apply to the observed steps where comparisons were HIGH or LOW.  
- No evidence for EQUAL comparisons (e.g., A=B, B=C, C=D).  
- **Tested possibility:** V1's effect is [ +1, 0, -1, +1 ] when A > B.  
- **Untested possibility:** V1's effect may vary based on tank values (e.g., C=0 → 0 change), but this is not supported by the problem's fixed-change premise.  
```
