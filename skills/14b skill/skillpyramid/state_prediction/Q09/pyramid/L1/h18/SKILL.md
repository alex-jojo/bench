---
name: state-prediction-q09-h18
description: |
  Skill for Instance Q09 with K3 split rearrangement reuse
---

### Skill for Instance Q09

**Supported Rules:**

1. **K1 (Red) - BOTH_LEFT**  
   - When both red cards are in positions 1–3, swap **position 3** (second red) with **position 6** (last card).  
   - *Evidence*: Trajectory H18, Step 1: R85 (pos 3) ↔ B17 (pos 6).

2. **K1 (Red) - SPLIT**  
   - When one red is in positions 1–3 and the other in 4–6, rotate the first three positions left (pos 4→1, pos 1→2, pos 2→3) and move the left red (pos 3) to **position 4**.  
   - *Evidence*: Trajectory H18, Step 4: [B78, B17, R49, G21, R85, G44] → [G21, B78, B17, R49, R85, G44].

3. **K3 (Green) - BOTH_RIGHT**  
   - When both green cards are in positions 4–6, swap **position 2** (first non-green in left) with **position 4** (first green in right).  
   - *Evidence*: Trajectory H18, Step 2: R49 (pos 2) ↔ G44 (pos 4).

4. **K2 (Blue) - BOTH_LEFT**  
   - When both blue cards are in positions 1–3, swap **position 2** (non-blue) with **position 3** (second blue), and move **position 4** (non-blue) to **position 3**.  
   - *Evidence*: Trajectory H18, Step 3: G44 (pos 2) ↔ B17 (pos 3), R49 (pos 4) → pos 3.

5. **K3 (Green) - SPLIT**  
   - [reuse skill: k3-green-split-rearrangement | when: green cards split across halves | provides: move left green to pos 4 and right green to pos 6]

**Unresolved Cases:**  
- No observations for K1 (BOTH_RIGHT), K2 (SPLIT). These cases remain untested and require further exploration.  

**Applicability:**  
- The above rules apply to the observed conditions in trajectory H18. Use them to guide key presses in similar states, but avoid assuming their validity in untested scenarios.  

**Cited Trajectory:**  
- H18: Steps 1–4 demonstrate the rules for K1 (BOTH_LEFT/SPLIT), K3 (BOTH_RIGHT), and K2 (BOTH_LEFT).
