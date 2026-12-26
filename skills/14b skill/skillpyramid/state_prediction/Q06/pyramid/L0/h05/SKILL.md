---
name: state-prediction-q06-h05
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
- **K2 (BOTH_LEFT):** Rotates the first four positions as [4, 1, 2, 3, 5, 6]. Observed in **H05** step 1: pressing K2 on [B65, R81, B12, G88, R29, G95] → [G88, B65, R81, B12, R29, G95].
- **K1 (BOTH_LEFT):** Swaps positions 2 and 6. Observed in **H05** step 3: pressing K1 on [G95, G88, B65, R81, B12, R29] → [G95, B65, R81, B12, R29, G88].
- **K3 (BOTH_RIGHT):** Rotates positions 4–6 as [B12, R29, R81]. Observed in **H05** step 5: pressing K3 on [G88, G95, B65, R81, B12, R29] → [G88, G95, B65, B12, R29, R81].

**Unresolved Cases:**
- **K3 (SPLIT):** The effect of K3 when red cards are split (positions 3 and 5) is partially observed in **H05** step 2, but the exact rule (e.g., swapping positions 1–6 or rotating other segments) remains unclear. Further evidence is needed to confirm.

**Applicability:**
- Use **K2 (BOTH_LEFT)** when both blue cards are in positions 1–3.
- Use **K1 (BOTH_LEFT)** when both green cards are in positions 1–3.
- Use **K3 (BOTH_RIGHT)** when both red cards are in positions 4–6.
- Avoid assuming K3 rules for SPLIT until more data is available.
