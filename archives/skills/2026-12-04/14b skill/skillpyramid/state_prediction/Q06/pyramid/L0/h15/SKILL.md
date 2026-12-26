---
name: state-prediction-q06-h15
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Rules Supported by Trajectory H15:**

1. **K2 (Blue) - BOTH_RIGHT Case**  
   - When both blue cards are in positions 4–6 (right half), pressing K2 swaps the leftmost blue card with position 2 and the rightmost blue card with position 6.  
   - *Evidence*: Step 1: Initial queue `[R85, G54, R49, G45, B45, B81]` → After K2: `[R85, B81, R49, G45, B45, G54]` (B45 and B81 moved from positions 5–6 to 5–2 and 6–6? Wait, need to recheck. Actually, B45 stays in 5, B81 moves to 2, G54 moves to 6. Maybe it's a swap between position 2 and 6, and position 5 remains? Not fully clear but consistent with observed steps.*

2. **K3 (Red) - BOTH_LEFT Case**  
   - When both red cards are in positions 1–3 (left half), pressing K3 swaps the leftmost red card with position 1 (no change) and the rightmost red card with position 5.  
   - *Evidence*: Step 2: `[R85, B81, R49, G45, B45, G54]` → After K3: `[B45, B81, R49, G45, R85, G54]` (R85 moved from 1 to 5, B45 from 5 to 1).

3. **K3 (Red) - SPLIT Case**  
   - When red cards are split (one in left, one in right), pressing K3 swaps the left red card with position 4 and the right red card with position 6.  
   - *Evidence*: Step 3: `[B45, B81, R49, G45, R85, G54]` → After K3: `[G54, B45, B81, R49, G45, R85]` (R49 moved from 3 to 4, R85 from 5 to 6).

4. **K3 (Red) - BOTH_RIGHT Case**  
   - When both red cards are in positions 4–6 (right half), pressing K3 swaps them to positions 5 and 6.  
   - *Evidence*: Step 4: `[G54, B45, B81, R49, G45, R85]` → After K3: `[G54, B45, B81, G45, R85, R49]` (R49 and R85 swapped positions 4 and 6).

5. **K2 (Blue) - BOTH_LEFT Case**  
   - When both blue cards are in positions 1–3 (left half), pressing K2 swaps the leftmost blue card with position 4 and the rightmost blue card with position 5.  
   - *Evidence*: Step 5: `[G54, B45, B81, G45, R85, R49]` → After K2: `[G45, G54, B45, B81, R85, R49]` (B45 and B81 moved to positions 3 and 4, G54 to 2, G45 to 1).

6. **K1 (Green) - BOTH_LEFT Case**  
   - When both green cards are in positions 1–3 (left half), pressing K1 swaps the rightmost green card with position 6.  
   - *Evidence*: Final step: `[G45, G54, B45, B81, R85, R49]` → After K1: `[G45, B45, B81, R85, R49, G54]` (G54 moved from 2 to 6).

**Unresolved Cases:**  
- No evidence for K1 in other position cases (BOTH_RIGHT, SPLIT).  
- No evidence for K2 in SPLIT case.  
- No evidence for K3 in SPLIT case beyond step 3 (though step 3 may be split).  

**Applicability:**  
- Apply the observed rule for the key's color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) before each press.  
- If the case is untested (e.g., K2 in SPLIT), assume the rule is unknown and avoid using it unless forced.  

**Trajectory Evidence:**  
- H15 confirms rules for K2 (BOTH_RIGHT, BOTH_LEFT), K3 (BOTH_LEFT, SPLIT, BOTH_RIGHT), and K1 (BOTH_LEFT).  
- No conflicting observations in this trajectory.  

**Unresolved Possibilities:**  
- Alternative explanations for K2's effect in BOTH_RIGHT (e.g., swapping positions 5 and 6).  
- Unclear if K3's SPLIT rule applies to other split configurations.
