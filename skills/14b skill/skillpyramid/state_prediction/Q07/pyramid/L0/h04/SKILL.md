---
name: state-prediction-q07-h04
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two blue cards are split (one in positions 1–3, one in 4–6), rotate positions 3–4–5–6 **left by one**.
- **K2 (R)**: When the two red cards are in the right half (positions 4–6), swap positions **2 and 6**.
- **K3 (G)**: When the two green cards are split (one in positions 1–3, one in 4–6), swap positions **3 and 6**.

**Applicability:**
- These rules are confirmed by the trajectory **H04**, which includes all observed cases for K1 (split), K2 (BOTH_RIGHT), and K3 (split). The rules align with transitions in steps 2–7 of the trajectory.

**Unresolved Cases:**
- **K1 (BOTH_LEFT/RIGHT)**: Not tested in the trajectory.
- **K2 (SPLIT/BOTH_LEFT)**: Not tested in the trajectory.
- **K3 (BOTH_LEFT/RIGHT)**: Not tested in the trajectory.

**Observations:**
- The terminal reward of 1 confirms the goal was reached using these rules. Intermediate steps (e.g., step 3 and 7 for K3) directly validate the swap between positions 3 and 6 when green cards are split. Similarly, K1’s rotation and K2’s swap are consistent with observed transitions.
