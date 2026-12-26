---
name: state-prediction-q06-h06
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **SPLIT** (one G in 1–3, one in 4–6): Swap positions **4 ↔ 6**.  
  - *Evidence:* Step 4 (trajectory H06) swapped positions 4 (R72) and 6 (B76).

- **K2 (B):**  
  - **BOTH_RIGHT** (both B in 4–6): Swap positions **2 ↔ 6**.  
    *Evidence:* Step 2 (trajectory H06) swapped positions 2 (R43) and 6 (B94).  
  - **SPLIT** (one B in 1–3, one in 4–6): Rotate the entire queue **left once** (move position 1 to 6, others shift left).  
    *Evidence:* Step 5 (trajectory H06) rotated [R43, G44, B94, B76, G63, R72] → [G44, B94, B76, G63, R72, R43].

- **K3 (R):**  
  - **BOTH_LEFT** (both R in 1–3): Swap positions **1 ↔ 5**.  
    *Evidence:* Step 1 (trajectory H06) swapped positions 1 (B76) and 5 (G44).  
  - **SPLIT** (one R in 1–3, one in 4–6): Move the left R to **position 4**, the right R to **position 1**.  
    *Evidence:* Step 3 (trajectory H06) moved R72 (pos 3) to 4 and R43 (pos 6) to 1.  
  - **BOTH_RIGHT** (both R in 4–6): Move the first R to **position 1**, the second R to **position 5**, shifting others left.  
    *Evidence:* Step 6 (trajectory H06) moved R72 (pos 5) to 1 and R43 (pos 6) to 5.

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches for K1, K2, and K3 are confirmed by multiple steps.
