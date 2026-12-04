---
name: state-prediction-q04-h11
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Key Rules:**

- **K1 (R):**  
  - *When both R cards are in the right half (positions 4–6), pressing K1 swaps the rightmost R to the front (position 1) and moves the original first card (position 1) to the end (position 6).*  
  - *Observation:* In trajectory H11, the initial R cards were in positions 4 (R18) and 6 (R82). Pressing K1 moved R82 to position 1 and B65 (originally position 1) to position 6.

- **K2 (G):**  
  - *When both G cards are in the left half (positions 1–3), pressing K2 swaps them to positions 3 and 4.*  
  - *When G cards are split (one in left, one in right), pressing K2 moves the right G to the left half (position 3) and the left G to the end (position 6).*  
  - *Observation:* In H11, pressing K2 on split G cards (positions 3 and 4) moved G44 to position 3 and G5 to position 6. Pressing K2 on split G cards (positions 2 and 5) moved G5 to position 4 and B65 (position 4) to position 3, aligning with the split rule.

- **K3 (B):**  
  - *When both B cards are in the right half (positions 4–6), pressing K3 shifts them to the left half (positions 3 and 4), maintaining their order.*  
  - *Observation:* In H11, B34 (position 5) and B65 (position 6) were moved to positions 3 and 4 after pressing K3.

**Unresolved Cases:**  
- No evidence yet for K1 when R cards are in the left half or split.  
- No evidence for K3 when B cards are in the left half or split.  
- The K2 rule for split G cards in H11 (step 5) involved swapping a B card (B65) with G5, which may indicate an additional edge case or interaction not yet observed.

**Applicability:**  
These rules are supported by trajectory H11's successful execution. They apply to the observed conditions but require further testing for untested scenarios (e.g., K1 with split R cards, K3 with left-half B cards).
