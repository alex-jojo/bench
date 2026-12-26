---
name: state-prediction-q01-h02
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When both red cards are in the left half (positions 1–3), **swap** them.  
  - *Evidence:* Trajectory H02 Step 1: Initial reds at positions 1 and 3 → swapped to positions 1 and 3 after K1.  

- **K2 (Blue):**  
  - **BOTH_RIGHT (both blue cards in positions 4–6):** Move the **leftmost** blue in the right half to the **front**.  
    - *Evidence:* Trajectory H02 Step 3: Blues at positions 4 and 5 → B79 (position 4) moved to front.  
  - **SPLIT (one blue in left half, one in right):** Move the **right** blue to the **front**.  
    - *Evidence:* Trajectory H02 Step 4: B12 (position 5) moved to front after K2.  

- **K3 (Green):** When split (one green in left half, one in right), **move the right green to the end**.  
  - *Evidence:* Trajectory H02 Step 2: G61 (position 5) moved to end after K3.  

**Unresolved Cases:**  
- No evidence for K1 when reds are split or both in the right half.  
- No evidence for K2 when blues are both in the left half or split (other than the tested SPLIT case).  
- No evidence for K3 when greens are both in the left/right halves.  

**Applicability:**  
Use the above rules for the tested conditions. For untested scenarios, assume alternative behavior unless further evidence is available.  

**Trajectory Reference:** H02 (steps 1–4).
