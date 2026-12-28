---
name: state-prediction-q05-h05
description: |
  Skill: Key Press Rearrangement Rules
---

```markdown
# Skill: Key Press Rearrangement Rules

**Rules Supported by Trajectory H05:**

- **K1 (B)**: When both B cards are **SPLIT** (one in each half), swap them to **front and back**.  
  - Example: B cards at positions 4 and 6 → move to 1 and 5.

- **K3 (G)**: When both G cards are **SPLIT**, move the **left G card to front**, keeping the right G card in the right half.  
  - Example: G cards at 4 and 6 → move left G to 1, right G stays at 6.

- **K2 (R)**: When both R cards are **BOTH_LEFT** (positions 1–3), move them to **right half**, preserving order.  
  - Example: R cards at 1 and 3 → move to 2 and 4.

**Unresolved Cases:**
- **K1 (B)**: When both B cards are **BOTH_RIGHT** (positions 4–6), no observed behavior.
- **K3 (G)**: When both G cards are **BOTH_RIGHT**, no observed behavior.
- **K2 (R)**: When both R cards are **BOTH_RIGHT**, no observed behavior.

**Evidence:**
- Trajectory H05 steps confirm rules for SPLIT and BOTH_LEFT cases for K1, K3, and K2.
- Untested scenarios (e.g., BOTH_RIGHT for any key) remain unresolved.
```
