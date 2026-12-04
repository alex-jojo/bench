---
name: state-prediction-q02-h09
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**

1. **K2 (G) - SPLIT:**  
   When both G cards are in different halves (one in positions 1–3, one in 4–6), the left G card is moved to the **end** (position 6).  
   - *Evidence:* Trajectory H09 Step 1: G65 (pos3) → pos6 after K2 press. G44 (pos5) remains in pos5.

2. **K1 (B) - SPLIT:**  
   When both B cards are in different halves, the right B card is moved to the **front** (position 1), and the left B card is moved to **position 3**.  
   - *Evidence:* Trajectory H09 Step 2: B58 (pos4) → pos1, B60 (pos2) → pos3 after K1 press.

3. **K3 (R) - SPLIT:**  
   When both R cards are in different halves, the right R card is moved to the **end** (position 6).  
   - *Evidence:* Trajectory H09 Step 3: R53 (pos4) → pos6 after K3 press.

**Unresolved Cases:**

- **K1 (B) - BOTH_LEFT:**  
  When both B cards are in positions 1–3, the observed effect (H09 Step 4) involved moving a G card (G65) from pos5 to pos2. This does not align with the B-inspection rule and may reflect an unrelated action or insufficient data.  
  - *Observation:* Trajectory H09 Step 4: Pressing K1 with B cards in pos1 and pos3 caused G65 (pos5) to move to pos2.  
  - *Status:* Untested possibility; no rule can be confirmed or ruled out based on this single step.

**Conclusion:**  
Apply the established rules for K2/SPLIT, K1/SPLIT, and K3/SPLIT. Avoid assuming a rule for K1/BOTH_LEFT without further evidence. The trajectory does not confirm or refute other possibilities for K1/BOTH_LEFT.
