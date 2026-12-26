---
name: state-prediction-q10-h20
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Observed Rules:**

1. **K2 (Blue - SPLIT):**  
   - When both blue cards are split (one in positions 1–3, one in 4–6), the **first blue card** (earlier in the queue) moves to **position 2**, and the **second blue card** (later in the queue) moves to **position 5**.  
   - *Evidence:* Trajectory H20 steps 2–4.  
   - *Untested Cases:* Both blue cards in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).

2. **K3 (Red - SPLIT):**  
   - When both red cards are split (one in positions 1–3, one in 4–6), the **first red card** (earlier in the queue) moves to **position 1**, and the **second red card** (later in the queue) moves to **position 3**.  
   - *Evidence:* Trajectory H20 steps 5–6.  
   - *Untested Cases:* Both red cards in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).

3. **K1 (Green - BOTH_LEFT):**  
   - When both green cards are in positions 1–3, they move to **positions 2 and 4** (exact pattern unclear without more data).  
   - *Evidence:* Trajectory H20 step 1.  
   - *Unresolved:* No further observations to confirm this rule's consistency or other branches (SPLIT, BOTH_RIGHT).

**Action Plan:**  
- Use K2 to resolve split blue cards by moving the first to position 2 and the second to 5.  
- Use K3 to resolve split red cards by moving the first to position 1 and the second to 3.  
- For K1, apply the provisional rule for BOTH_LEFT, but monitor for contradictions.  

**Limitations:**  
- K1’s rules are based on a single observation; further testing is needed.  
- No evidence for K2/K3 in BOTH_LEFT or BOTH_RIGHT scenarios.  

**Trajectory Reference:** H20.
