---
name: state-prediction-tk02-h03
description: |
  Skill: Valve Action Effects Based on Comparison
---

```markdown
## Skill: Valve Action Effects Based on Comparison

### Supported Rules
1. **Valve V2 (B & C):**
   - **LOW (B < C):** A decreases by 1, B increases by 1, D increases by 1.  
     *Example:* Trajectory H03, step 1: [8,5,7,9] → [7,6,7,10].  
   - **HIGH (B > C):** A decreases by 1, B and C remain unchanged.  
     *Example:* Trajectory H03, step 5: [5,7,5,11] → [4,7,5,11].  
   - **EQUAL (B = C):** Untested.  

2. **Valve V1 (A & B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.  
     *Example:* Trajectory H03, step 3: [6,7,7,11] → [7,7,7,11].  
   - **HIGH (A > B):** Untested.  
   - **EQUAL (A = B):** Untested.  

3. **Valve V3 (C & D):**
   - **LOW (C < D):** C decreases by 1, D remains unchanged.  
     *Example:* Trajectory H03, step 4: [7,7,7,11] → [6,7,6,11].  
   - **HIGH (C > D):** Untested.  
   - **EQUAL (C = D):** Untested.  

### Unresolved Cases
- **EQUAL comparisons** for all valves lack direct evidence.  
- **HIGH comparisons** for V1 and V3 are untested.  
- **D's behavior** during V2's LOW case (e.g., D increases by 1) is specific to this instance and may not generalize.  

### Applicability
- Rules apply to the observed cases in trajectory H03.  
- Unresolved cases require further testing.  
```
