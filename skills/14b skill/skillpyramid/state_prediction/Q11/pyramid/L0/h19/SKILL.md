---
name: state-prediction-q11-h19
description: |
  Skill:
---

### Skill:  
**Key Actions for Split Branches in Q11**  

- **K1 (Red)**: When both red cards are split (one in positions 1–3, one in 4–6), **rotate the first three cards left once** (e.g., [A,B,C] → [B,C,A]).  
  - *Evidence*: Trajectory H19 steps 1–2 show this rule applied twice.  

- **K3 (Blue)**: When both blue cards are split, **swap the second and third cards in the first half** (positions 2 ↔ 3).  
  - *Evidence*: Trajectory H19 steps 3–4 and 6 confirm this swap.  

- **K2 (Green)**: When both green cards are split, **swap cards in positions 4 and 6**.  
  - *Evidence*: Trajectory H19 step 5 shows this swap; step 6’s unchanged state may indicate the swap was already executed.  

**Unresolved Cases**:  
- Rules for **BOTH_LEFT** (both inspected cards in positions 1–3) or **BOTH_RIGHT** (both in 4–6) are untested in this trajectory.  
- No evidence supports or contradicts rules for other branches.  

**Applicability**:  
- Apply the above rules only when the branch is **SPLIT** for the respective key.  
- Use trajectory H19 as a reference for observed behavior.
