---
name: state-prediction-q01-h17
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Key Actions and Observed Effects:**

1. **K1 (R - Red):**
   - **When both R cards are SPLIT (one in positions 1–3, one in 4–6):**  
     Swap the **first two positions** of the queue.  
     *Evidence:* Trajectory H17, Step 1: R cards at positions 1 and 4 → after K1, positions 1 and 2 are swapped.  
     *Unconfirmed:* Whether this rule applies to all SPLIT cases (only one observed instance).

2. **K2 (B - Blue):**
   - **When both B cards are BOTH_RIGHT (positions 4–6):**  
     Move the **first B in the right half** to the **front (position 1)**.  
     *Evidence:* Trajectory H17, Step 2: B cards at positions 4 and 6 → after K2, B79 (position 4) moves to position 1.  
   - **When B cards are SPLIT (one in 1–3, one in 4–6):**  
     Swap the positions of the two B cards.  
     *Evidence:* Trajectory H17, Step 3: B12 (position 6) and B79 (position 1) → after K2, they swap to positions 1 and 6.

3. **K3 (G - Green):**
   - **When both G cards are SPLIT (one in 1–3, one in 4–6):**  
     Swap the G cards and move the **left G to position 4** and the **right G to position 5**.  
     *Evidence:* Trajectory H17, Step 4: G72 (position 3) and G61 (position 5) → after K3, G61 moves to position 4 and G72 to position 5.  
     *Unconfirmed:* Whether this rule applies universally (only one observed instance).

**Unresolved Cases:**  
- K3’s SPLIT behavior (only one example observed).  
- K1’s rule when R cards are BOTH_LEFT or BOTH_RIGHT (no observed cases).  

**Applicability:**  
Use the above rules for K1, K2, and K3 based on the color configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of their assigned color. Avoid assuming rules not supported by the data.  

**Trajectory Reference:**  
- H17: Observed effects for K1 (SPLIT), K2 (BOTH_RIGHT → SPLIT), and K3 (SPLIT).
