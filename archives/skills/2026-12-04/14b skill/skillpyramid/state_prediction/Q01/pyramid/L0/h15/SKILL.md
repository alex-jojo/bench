---
name: state-prediction-q01-h15
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K2 (Blue) Swap on Split:** When both Blue cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps their positions.  
  - **Evidence:** Trajectory H15, steps 3 and 4:  
    - Before K2: `[B4, G54, R82, R45, G84, B58]` (Blue cards at positions 1 and 6).  
    - After K2: `[B58, G54, R82, R45, G84, B4]` (Blue cards swapped).  
    - Repeating this step later swaps them back, confirming the action is deterministic and reversible.  

**Unresolved Cases:**
- **K1 (Red) on Both Right:** When both Red cards are in positions 4–6 (e.g., `[R45, R82]`), pressing K1 moves R45 to position 5 and R82 to 6 (H15, step 1). This is the only observed case; no general rule is confirmed (e.g., whether this is a shift, swap, or conditional action).  
- **K3 (Green) on Split:** When Green cards are split (e.g., `[G54]` in 1–3 and `[G84]` in 4–6), pressing K3 moves G84 to position 6 and swaps it with R82 (H15, step 2). This is untested for other splits or configurations.  

**Applicability:**  
- Use **K2 (Blue)** to swap split Blue cards.  
- Avoid assuming rules for K1 or K3 without further evidence (e.g., K1’s "both right" behavior or K3’s split behavior may vary).  

**Unresolved:** Whether K1 or K3 actions depend on other factors (e.g., card IDs, positions beyond halves).
