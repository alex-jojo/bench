---
name: state-prediction-q04-h01
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

1. **K3 (Blue):**  
   - **BOTH_LEFT** (both blue cards in positions 1–3): Swap positions **1 ↔ 3**.  
     *Evidence:* Trajectory H01 steps 1–2 show this swap when pressing K3 with blue cards in positions 1–3.

2. **K2 (Green):**  
   - **BOTH_RIGHT** (both green cards in positions 4–6): Move the rightmost green card to position 1 and the leftmost green card to position 5 (equivalent to swapping positions **1 ↔ 6** and **4 ↔ 5**).  
     *Evidence:* Trajectory H01 step 3 shows this when pressing K2 with green cards in positions 4–6.  
   - **BOTH_LEFT** (both green cards in positions 1–3): Swap positions **2 ↔ 4**.  
     *Evidence:* Trajectory H01 step 5 confirms this when pressing K2 with green cards in positions 1–3.

**Unresolved Cases:**  
- **K2 (Green) with SPLIT** (one green card in positions 1–3, the other in 4–6): The rearrangement is not fully determined by the trajectory. For example, in H01 step 4, pressing K2 with green cards in positions 1 and 5 resulted in swapping positions 3 ↔ 6, but this may not generalize without further evidence.

**Applicability:**  
- Use the above rules for K3 and K2 in their respective branches (BOTH_LEFT, BOTH_RIGHT).  
- Avoid assuming SPLIT behavior for K2 until more data is available.  

**Trajectory Reference:**  
- Confirmed by H01 steps 1–5, with reward 1 achieved via the described rules.
