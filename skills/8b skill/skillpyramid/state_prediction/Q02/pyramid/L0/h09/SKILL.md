---
name: state-prediction-q02-h09
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
1. **K1 (Blue, B):**
   - **SPLIT**: Moves the right B card to position 1 and the left B card to position 3.  
     *Example:* In step 2, B cards were at positions 2 and 4 → after action, they moved to positions 1 and 3.
   - **BOTH_LEFT**: No observable effect (queue unchanged).  
     *Example:* Step 4, B cards at positions 1 and 3 → queue remains the same after pressing K1.

2. **K2 (Green, G):**
   - **SPLIT**: Moves the left G card to position 5 and the right G card to position 6.  
     *Example:* Step 1, G cards at positions 3 and 5 → after action, they moved to positions 5 and 6.
   - **BOTH_LEFT**: Untested (no observed case).  
   - **BOTH_RIGHT**: Untested (no observed case).

3. **K3 (Red, R):**
   - **SPLIT**: Moves the right R card to position 6.  
     *Example:* Step 3, R cards at positions 2 and 4 → after action, right R moved to position 6.
   - **BOTH_LEFT/RIGHT**: Untested (no observed case).

### Observations
- **K1's SPLIT rule** consistently swaps B cards to positions 1 and 3.  
- **K2's SPLIT rule** relocates G cards to the right half (positions 5 and 6).  
- **K3's SPLIT rule** moves the right R card to the end (position 6).  
- **K1's BOTH_LEFT case** (step 4) had no effect, suggesting either a rule gap or a terminal state.  

### Unresolved Cases
- **K1's BOTH_LEFT/RIGHT**: No data to confirm behavior.  
- **K2's BOTH_LEFT/BOTH_RIGHT**: No observed cases.  
- **K3's BOTH_LEFT/BOTH_RIGHT**: No observed cases.  

### Notes
- The rules are derived from the provided trajectory (H09) and assume consistent behavior for the same key and case.  
- Untested cases may behave differently, requiring further exploration.  
```
