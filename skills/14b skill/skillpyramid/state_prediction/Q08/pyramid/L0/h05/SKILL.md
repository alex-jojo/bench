---
name: state-prediction-q08-h05
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

1. **K1 (G) - SPLIT**:  
   When the two G cards are split (one in positions 1-3, one in 4-6), **swap positions 1 and 4**.  
   - Confirmed in steps H05-2 and H05-4.  
   - Example: Before: `["B58","G41","R5","R61","B62","G76"]` → After: `["R61","G41","R5","B58","B62","G76"]`.

2. **K2 (R) - BOTH_RIGHT**:  
   When the two R cards are in positions 4-6, **swap positions 3 and 5**.  
   - Confirmed in step H05-1.  
   - Example: Before: `["B58","G41","B62","R61","R5","G76"]` → After: `["B58","G41","R5","R61","B62","G76"]`.

3. **K3 (B) - SPLIT**:  
   When the two B cards are split (one in positions 1-3, one in 4-6), **rotate the entire queue right once**.  
   - Confirmed in step H05-6.  
   - Example: Before: `["G76","B58","R61","G41","R5","B62"]` → After: `["B62","G76","B58","R61","G41","R5"]`.

**Unresolved Case:**  
- **K3 (B) - BOTH_RIGHT**:  
  Inconsistent results observed in steps H05-3 and H05-5. Further evidence is needed to determine a consistent rule for this branch.  

**Observations:**  
- The trajectory successfully reached the goal by applying the confirmed rules.  
- Failed episodes (if any) would provide additional constraints, but this instance's evidence supports the above rules.  

**Note:**  
Always verify the card positions for the target color before applying a key press. The rules for K3 in the `BOTH_RIGHT` branch remain ambiguous and require further testing.
