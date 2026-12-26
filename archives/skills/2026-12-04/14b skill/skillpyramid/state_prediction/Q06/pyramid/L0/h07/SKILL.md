---
name: state-prediction-q06-h07
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules:**
- **K1 (G):** When both G cards are in positions 1–3 (BOTH_LEFT), pressing K1 moves them to the first two positions. In trajectory H07, G5 (pos 1) and G4 (pos 3) became G5 (pos 1) and G4 (pos 2) after pressing K1. This suggests a leftward consolidation of G cards.
- **K2 (B):** When both B cards are in positions 4–6 (BOTH_RIGHT), pressing K2 swaps the G cards in positions 2 and 6. In H07, G5 (pos 2) and G4 (pos 6) swapped after K2 was pressed, while B cards remained in positions 4–5.
- **K3 (R):** 
  - When both R cards are in positions 1–3 (BOTH_LEFT), pressing K3 moves them to positions 3 and 5. In H07, R17 (pos 1) and R26 (pos 3) became R26 (pos 3) and R17 (pos 5).
  - When R cards are split (one in 1–3, one in 4–6), pressing K3 moves them to positions 4 and 6. In H07, R26 (pos 3) and R17 (pos 5) became R26 (pos 4) and R17 (pos 6).

**Applicability:**
- These rules apply to the observed cases in trajectory H07. The same key and case (e.g., K2 with BOTH_RIGHT) consistently produced the same rearrangement in this instance.
- **Unresolved Cases:** No evidence exists for K1 when G cards are split, K2 when B cards are split, or K3 when R cards are in BOTH_RIGHT. These scenarios remain untested and could yield different outcomes.

**Evidence:**
- Trajectory H07 confirms the above rules for the tested cases. The terminal reward of 1 indicates the goal was achieved using these actions. Other trajectories would be needed to generalize or refute these rules.
