---
name: state-prediction-q05-h06
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules from Trajectory H06:**

1. **K1 (B) - Split Case**  
   When both blue cards are split (one in positions 1–3, one in 4–6), pressing **K1** moves the left blue card to the **front** (position 1) and the right blue card to **position 4**.  
   - *Evidence*: Steps 3 and 5 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, G12, G35, B77, ...]` → After: `[B77, ..., B97, ...]` (B77 moves to front, B97 to position 4).  

2. **K2 (R) - BOTH_LEFT Case**  
   When both red cards are in the left half (positions 1–3), pressing **K2** swaps the first two elements of the queue and moves the red cards to **positions 3 and 4**.  
   - *Evidence*: Step 7 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, R40, R20, ...]` → After: `[G12, B97, R40, R20, ...]`.  

3. **K2 (R) - BOTH_RIGHT Case**  
   When both red cards are in the right half (positions 4–6), pressing **K2** swaps **positions 2 and 4**.  
   - *Evidence*: Step 2 (trajectory H06).  
   - *Example*:  
     - Before: `[B97, B77, G35, G12, R40, R20]` → After: `[B97, G12, G35, B77, R40, R20]`.  

4. **K3 (G) - BOTH_RIGHT Case**  
   When both green cards are in the right half (positions 4–6), pressing **K3** swaps **positions 1 and 4**.  
   - *Evidence*: Step 6 (trajectory H06).  
   - *Example*:  
     - Before: `[B77, R40, R20, B97, G35, G12]` → After: `[B97, R40, R20, B77, G35, G12]`.  

**Unresolved Cases:**  
- **K2 (R) - SPLIT Case**: Only observed in step 1 (trajectory H06), where pressing K2 when red cards were split (positions 2 and 6) caused R40 to move to position 5 and other positional swaps. Further testing is needed to confirm if this is a consistent rule or an isolated effect.  
- **K3 (G) - BOTH_LEFT Case**: Only observed in step 4 (trajectory H06), where pressing K3 when green cards were in positions 1–2 caused G35 to move to position 6. The exact mechanism (e.g., swapping with position 6) requires additional validation.  

**Applicability:**  
Use the above rules when the color state (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed conditions. For untested cases (e.g., K2/SPLIT, K3/BOTH_LEFT), avoid assuming the rule unless further evidence confirms it.  

**Cited Trajectory:**  
- *H06*: Steps 1–7 (all transitions).  
- *Reward*: 1 (goal reached within budget).
