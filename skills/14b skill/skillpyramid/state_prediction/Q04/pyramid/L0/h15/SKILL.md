---
name: state-prediction-q04-h15
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**

- **K1 (R):**  
  - *BOTH_RIGHT* (both R cards in positions 4–6): Swap **positions 1 and 6**.  
    - *Evidence*: Step 3 (before: [B4, G39, G7, R55, R57, B24] → after: [B24, G39, G7, R55, R57, B4]), Step 5 (before: [B24, G39, G7, B4, R57, R55] → after: [R55, G39, B4, R57, B24, G7]).  
  - *SPLIT* (R cards in both halves): Unconfirmed behavior (Step 6: no change, but this may be an edge case or require more data).  

- **K2 (G):**  
  - *SPLIT* (one G in positions 1–3, one in 4–6): Swap **positions 3 and 4**.  
    - *Evidence*: Step 1 (before: [B4, G39, R55, G7, B24, R57] → after: [B4, G39, G7, B24, R57, R55]).  

- **K3 (B):**  
  - *SPLIT* (one B in positions 1–3, one in 4–6):  
    - If the right B is in **position 4**, swap **positions 4 and 6**.  
      - *Evidence*: Step 2 (before: [B4, G39, G7, B24, R57, R55] → after: [B4, G39, G7, R55, R57, B24]).  
    - If the right B is in **position 6**, swap **positions 1 and 6**.  
      - *Evidence*: Step 3 (before: [B4, G39, G7, R55, R57, B24] → after: [B24, G39, G7, R55, R57, B4]).  
  - *BOTH_RIGHT* or *BOTH_LEFT*: Unconfirmed (no observed steps with this condition).  

**Unresolved Cases:**  
- K1 (R) with *SPLIT* (e.g., R cards in positions 1 and 5).  
- K3 (B) with *BOTH_LEFT* or *BOTH_RIGHT*.  
- K2 (G) with *BOTH_LEFT* or *BOTH_RIGHT*.  

**Trajectory IDs Cited:** H15 (steps 1–6).  

**Conclusion:** Apply the confirmed rules for *BOTH_RIGHT* (K1), *SPLIT* (K2, K3), and note untested conditions.
