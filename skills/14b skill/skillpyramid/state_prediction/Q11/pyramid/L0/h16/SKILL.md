---
name: state-prediction-q11-h16
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**

1. **K3 (B) - BOTH_LEFT:**  
   When both B cards are in positions 1–3, pressing **K3** swaps **position 1** with **position 4**.  
   - *Evidence:*  
     - Trajectory H16, Step 1: `[G23, B4, B18, R21, R90, G43]` → `[R21, B4, B18, G23, R90, G43]` (positions 1 and 4 swapped).  
     - Trajectory H16, Step 4: `[B4, B18, G23, R21, G43, R90]` → `[R21, B18, G23, B4, G43, R90]` (positions 1 and 4 swapped).  

2. **K2 (G) - BOTH_RIGHT:**  
   When both G cards are in positions 4–6, pressing **K2** moves the **first card of the left half (position 1)** to the **end (position 6)**.  
   - *Evidence:*  
     - Trajectory H16, Step 2: `[R21, B4, B18, G23, R90, G43]` → `[B4, B18, G23, R90, G43, R21]` (R21 moved from position 1 to 6).  

3. **K2 (G) - SPLIT:**  
   When G cards are split (one in 1–3, one in 4–6), pressing **K2** swaps **positions 4 and 6**.  
   - *Evidence:*  
     - Trajectory H16, Step 3: `[B4, B18, G23, R90, G43, R21]` → `[B4, B18, G23, R21, G43, R90]` (positions 4 and 6 swapped).  

**Unresolved Cases:**  
- No observations for **K2 (G) - BOTH_LEFT** or **K3 (B) - BOTH_RIGHT/SPLIT**. These cases remain untested and could have different rules.  
- No evidence confirms that the above rules are *always* effective; further trials are needed to validate or refine these patterns.  

**Applicability:**  
Use the above rules when the respective color conditions (BOTH_LEFT, BOTH_RIGHT, SPLIT) are met. Avoid assuming these rules apply to unobserved configurations (e.g., K3 with B cards split).  

**Trajectory Cited:** H16.
