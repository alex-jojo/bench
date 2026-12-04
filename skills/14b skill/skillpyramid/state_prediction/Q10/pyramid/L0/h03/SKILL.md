---
name: state-prediction-q10-h03
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 6**.  
    *Evidence:* Trajectory H03, step 2: [B99, G4, G41, R33, B94, R36] → [R36, B99, G4, G41, R33, B94].
  - **BOTH_RIGHT (positions 4–6):** Swap positions **4 ↔ 6**.  
    *Evidence:* Trajectory H03, step 4: [R33, R36, B99, G4, G41, B94] → [R33, R36, B99, G41, B94, G4].

- **K2 (B):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **3 ↔ 5**.  
    *Evidence:* Trajectory H03, step 1: [B99, G4, B94, R33, G41, R36] → [B99, G4, G41, R33, B94, R36].

- **K3 (R):**
  - **BOTH_LEFT (positions 1–3):** Swap positions **1 ↔ 2**.  
    *Evidence:* Trajectory H03, step 5: [R33, R36, B99, G41, B94, G4] → [R36, B99, G41, B94, G4, R33].
  - **SPLIT (one in left, one in right):** Move left R to position **2** and right R to position **1**.  
    *Evidence:* Trajectory H03, step 3: [R36, B99, G4, G41, R33, B94] → [R33, R36, B99, G4, G41, B94].

**Unresolved Cases:**
- The SPLIT rule for **K3** is based on a single observation and may not generalize. No other trajectories confirm or refute this behavior.
- No evidence yet for **K3** when both Rs are in the right (BOTH_RIGHT) or for **K2** when Bs are split or in the right. These remain untested. 

**Applicability:**  
Apply the above rules when the inspected color’s two cards are in the specified configuration. Use observed patterns cautiously for untested cases.
