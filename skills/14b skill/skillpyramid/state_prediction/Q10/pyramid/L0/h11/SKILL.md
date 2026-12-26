---
name: state-prediction-q10-h11
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):** When both G cards are **SPLIT** (one in positions 1–3, one in 4–6), swap positions **1 ↔ 3**.  
  *Evidence:* Trajectory H11, Step 1: `["G88", "B47", "B40", ...]` → `["B40", "B47", "G88", ...]`.

- **K3 (R):** When both R cards are **BOTH_RIGHT** (positions 4–6), swap positions **2 ↔ 6**.  
  *Evidence:* Trajectory H11, Step 2: `["...", "R40", "R41"]` → `["...", "R41", "...", "B47"]`.

- **K2 (B):** When both B cards are **SPLIT**, rotate positions **2–6 left by one** (e.g., `[X, Y, Z, A, B]` → `[Y, Z, A, B, X]`).  
  *Evidence:* Trajectory H11, Steps 3–4: Both SPLIT cases follow this rotation.

**Unresolved Cases:**
- **K1** with G cards in **BOTH_LEFT** or **BOTH_RIGHT**.
- **K3** with R cards in **SPLIT**.
- **K2** with B cards in **BOTH_LEFT** or **BOTH_RIGHT**.

**Applicability:**  
Use the above rules for the observed branches. Other scenarios remain untested and may require further validation.
