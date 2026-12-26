---
name: state-prediction-q02-h10
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 swaps positions **1 ↔ 4**.  
  *Evidence*: In trajectory H10, initial queue had R98 (pos 4) and R93 (pos 6). After K3, R98 moved to pos 1, and B13 (originally pos 1) moved to pos 4.  

- **K1 (B) - SPLIT**: When blue cards are split (one in 1–3, one in 4–6), pressing K1 swaps **pos 1 ↔ 4** and **pos 2 ↔ 3**.  
  *Evidence*: In H10, after K3, B64 (pos 3) and B13 (pos 4) were split. Pressing K1 swapped pos 1 (R98) ↔ 4 (B13) and pos 2 (G23) ↔ 3 (B64).  

**Unresolved Cases:**
- **K1 (B) - BOTH_LEFT**: No observed behavior. The trajectory only tested K1 with split B cards.  
- **K1 (B) - BOTH_RIGHT**: Not tested.  
- **K2 (G)**: No steps involved K2 in this trajectory.  

**Applicability:**  
Use the above rules for the tested conditions. For untested scenarios (e.g., K1 with both B cards in the same half or K2), no conclusions can be drawn from this data.  

**Trajectory Reference:**  
- *H10* confirms the rules for K3 (BOTH_RIGHT) and K1 (SPLIT).
