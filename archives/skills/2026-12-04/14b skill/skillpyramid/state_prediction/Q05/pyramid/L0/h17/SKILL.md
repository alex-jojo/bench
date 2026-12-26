---
name: state-prediction-q05-h17
description: |
  Skill for Instance Q05
---

### Skill for Instance Q05

**Supported Rules:**
- **K1 (B):** When both blue cards are in positions 1–3 (**BOTH_LEFT**), swap positions **3 ↔ 5**.
- **K2 (R):** When both red cards are in positions 4–6 (**BOTH_RIGHT**), swap positions **2 ↔ 4**.
- **K3 (G):** When green cards are split (one in 1–3, one in 4–6, **SPLIT**), swap positions **3 ↔ 5**.

**Applicability:**
- These rules are confirmed by transitions in trajectory **H17**:
  - **K1** in **BOTH_LEFT** (step 1): Swapped B71 (pos 3) ↔ G29 (pos 5).
  - **K2** in **BOTH_RIGHT** (steps 2 and 7): Swapped positions 2 ↔ 4 (e.g., G34 ↔ R41).
  - **K3** in **SPLIT** (step 3): Swapped positions 3 ↔ 5 (G29 ↔ B71).

**Unresolved Cases:**
- **K1** in **SPLIT** or **BOTH_RIGHT** (not observed in H17).
- **K2** in **SPLIT** or **BOTH_LEFT** (e.g., step 4: red cards in positions 3 and 6).
- **K3** in **BOTH_LEFT** or **BOTH_RIGHT** (not tested in H17).

**Note:** A single trajectory cannot confirm "always" or "never" rules. For example, K3's **SPLIT** rule might not apply if green cards are in positions 2 and 5 (not tested).
