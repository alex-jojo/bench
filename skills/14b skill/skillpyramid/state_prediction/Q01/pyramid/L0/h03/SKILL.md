---
name: state-prediction-q01-h03
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Key Rules Identified:**

1. **K3 (G) - BOTH_LEFT**  
   - *Observation:* When both G cards are in positions 1–3, move the **leftmost G** to the end.  
   - *Evidence:* Trajectory H03, step 1: G16 (pos1) and G62 (pos2) → G62 stays in pos1, G16 moves to pos6.  
   - *Unresolved:* No other examples of K3's BOTH_LEFT case.

2. **K2 (B) - SPLIT**  
   - *Observation:* When B cards are split (one in 1–3, one in 4–6), **swap their positions**.  
   - *Evidence:* Trajectory H03, step 2: B59 (pos3) and B33 (pos5) → swapped to pos5 and pos3.  
   - *Unresolved:* Only one example; no confirmation of other SPLIT behaviors.

3. **K2 (B) - BOTH_RIGHT**  
   - *Observation:* When both B cards are in positions 4–6, move the **leftmost B in the right half** to the front.  
   - *Evidence:* Trajectory H03, step 4: B33 (pos4) and B59 (pos5) → B33 moves to pos1.  
   - *Unresolved:* Only one example; no confirmation of other BOTH_RIGHT behaviors.

4. **K1 (R) - SPLIT**  
   - *Observation:* When R cards are split (one in 1–3, one in 4–6), move the **right R to front** and the **left R to pos3**.  
   - *Evidence:* Trajectory H03, step 3: R9 (pos2) and R35 (pos4) → R35 to pos1, R9 to pos3.  
   - *Unresolved:* Only one example; cannot confirm this as an always rule.

**Unconfirmed Cases:**  
- K1's SPLIT rule is based on a single step.  
- No evidence for K1's BOTH_LEFT or BOTH_RIGHT cases.  
- No evidence for K3's SPLIT or BOTH_RIGHT cases.  

**Action Plan:**  
Apply the above rules for K3, K2, and K1 when their respective color pairs are in the observed branches. For untested cases (e.g., K1's SPLIT), proceed with caution and consider alternative explanations.
