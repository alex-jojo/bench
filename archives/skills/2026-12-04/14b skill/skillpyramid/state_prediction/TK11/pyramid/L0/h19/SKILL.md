---
name: state-prediction-tk11-h19
description: |
  Provisional Skill: Valve Behavior from Trajectory H19
---

### Provisional Skill: Valve Behavior from Trajectory H19

**Supported Rules:**
1. **V1 (A-B):** When A is HIGH compared to B, B increases by +1, and A remains unchanged.  
   - Observed in step 4: [6,2,5,5] → [6,3,5,5] (B+1, A=0).  

2. **V3 (C-D):**  
   - When C is HIGH compared to D, C decreases by -1, and D remains unchanged.  
     - Observed in step 3: [6,3,6,5] → [6,2,5,5] (C-1, D=0).  
   - When C is EQUAL to D, C increases by +1, and D decreases by -1.  
     - Observed in step 5: [6,3,5,5] → [6,2,6,4] (C+1, D-1).  

**Unresolved Cases:**  
- **V2 (B-C):** When B is LOW compared to C, the behavior is inconsistent:  
  - Steps 1 and 6: B-1, C=0 (e.g., [6,5,6,3] → [6,4,6,4]).  
  - Step 2: B-1, C-1, D+1 (e.g., [6,4,6,4] → [6,3,6,5]).  
    - **Conflict:** D should not change under V2 (assigned to B-C), suggesting a data anomaly or untested edge case.  

**Untested Possibilities:**  
- V2's effect when B is LOW may depend on other factors (e.g., tank D's state), but this is not supported by evidence.  
- No observations for V2 when B is HIGH or EQUAL.  

**Conclusion:**  
The rules for V1 and V3 are well-supported by trajectory H19. For V2, the LOW comparison case shows partial consistency but requires further testing to resolve contradictions.
