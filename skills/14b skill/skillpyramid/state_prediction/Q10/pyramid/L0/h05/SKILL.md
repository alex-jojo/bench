---
name: state-prediction-q10-h05
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Observed Rules:**
- **When both cards of the pressed key's color are in the same half (BOTH_LEFT or BOTH_RIGHT):**
  - If **BOTH_LEFT**, the two cards shift left by one position (e.g., positions 2 and 3 → 1 and 2), and the card at position 1 moves to the end.
  - If **BOTH_RIGHT**, the two cards shift left by one position (e.g., positions 5 and 6 → 4 and 5), and the card at position 4 moves to the end.

**Supported by Trajectory H05:**
- **K1 (G)** in step 2: Both G cards in positions 5 and 6 (BOTH_RIGHT). After pressing, G cards move to 4 and 5, and B65 (position 4) moves to 6.
- **K3 (R)** in step 3: Both R cards in positions 2 and 3 (BOTH_LEFT). After pressing, R cards move to 1 and 2, and B39 (position 1) moves to 6.

**Unresolved Cases:**
- **Split cases (one card in each half)** are not yet tested. For example, pressing K2 (B) when split (positions 1 and 5) in step 1 resulted in B65 moving to position 4, but the pattern is unclear. This requires further observation to confirm or refute.

**Limitations:**
- The rule applies only to **BOTH_LEFT** and **BOTH_RIGHT** scenarios. No evidence yet for split-case behavior.
- The terminal reward of 0 suggests the skill was insufficient to reach the goal, possibly due to untested split-case rules or incomplete application of the observed rules.

**Future Application:**
- Use the **BOTH_LEFT** and **BOTH_RIGHT** rules to manipulate cards when their color's two cards are in the same half.
- Avoid assuming split-case behavior without further evidence.
