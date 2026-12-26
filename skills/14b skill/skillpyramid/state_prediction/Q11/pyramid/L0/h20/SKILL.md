---
name: state-prediction-q11-h20
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (Red)**: When both red cards are in the *right half* (positions 4–6), **swap positions 2 and 5**.  
  - *Evidence*: Step 3 of trajectory H20 swaps R52 (pos 2) with B60 (pos 5).  
- **K2 (Green)**: When both green cards are in the *right half* (positions 4–6), **rotate the entire queue left by one** (pos 1→2→3→4→5→6→1).  
  - *Evidence*: Step 1 of H20 rotates the queue from [R62, B80, B60, G9, G17, R52] to [B80, B60, G9, G17, R52, R62].  
- **K3 (Blue)**:  
  - When both blue cards are in the *left half* (positions 1–3), **swap positions 1 and 4**.  
    - *Evidence*: Step 2 of H20 swaps B80 (pos 1) with G17 (pos 4).  
  - When both blue cards are in the *right half* (positions 4–6), **swap positions 3 and 6**.  
    - *Evidence*: Step 4 of H20 swaps G9 (pos 3) with R62 (pos 6).  

**Unresolved Cases:**  
- No evidence for **K1** or **K3** when their target colors are *split* (one in left half, one in right half).  
- No evidence for **K2** when green cards are in the *left half* (BOTH_LEFT) or *split*.  

**Applicability:**  
Apply the above rules based on the current queue state and the branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT) determined by the positions of the target color.  

**Trajectory Cited:** H20 (steps 1–4).
