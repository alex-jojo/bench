---
name: state-prediction-q06-h13
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (G color):**  
   - **SPLIT** (one G in positions 1–3, one in 4–6): Swap positions 4 and 6.  
     - *Evidence:* Steps 3, 5, 7 in trajectory H13.  
     - Example: Before `[R67, B69, G96, B80, G93, R22]` → After `[R67, B69, G96, R22, G93, B80]` (positions 4 and 6 swapped).

2. **K2 (B color):**  
   - **BOTH_LEFT** (both B in positions 1–3): Move to positions 2 and 4.  
     - *Evidence:* Step 2 in H13.  
     - Example: Before `[B69, G96, B80, ...]` → After `[R67, B69, G96, B80, ...]` (B69→2, B80→4).  
   - **SPLIT** (one B in 1–3, one in 4–6):  
     - Move the left B to position 1, and the right B to position (original position −1).  
     - *Evidence:* Steps 4 and 6 in H13.  
     - Example: Step 4: B69 (pos 2) → 1, B80 (pos 6) → 5.  
     - Example: Step 6: B69 (pos 1) → 6, B80 (pos 5) → 4.

3. **K3 (R color):**  
   - **BOTH_RIGHT** (both R in positions 4–6): Swap positions 5 and 6.  
     - *Evidence:* Step 1 in H13.  
     - Example: Before `[..., R22, R67]` → After `[..., R67, R22]` (positions 5 and 6 swapped).  
     - *Note:* Only one observation; rule is provisional.

**Unresolved Cases:**  
- K3’s rule for other branches (BOTH_LEFT, SPLIT) is untested.  
- K2’s rule for SPLIT may require further validation if the right B’s position affects the target position (e.g., pos 5 → 4 vs. pos 6 → 5).  

**Applicability:**  
- Use the above rules for the observed branches. For untested cases, avoid assumptions.  
- Terminal reward was 0, indicating the goal was not reached within the budget, but individual steps followed the derived rules.  

**Trajectory Reference:**  
- *H13* (steps 1–7) confirms the rules for K1 (SPLIT), K2 (BOTH_LEFT, SPLIT), and K3 (BOTH_RIGHT).
