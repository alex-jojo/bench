---
name: state-prediction-q06-h12
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Supported Rules:**
- **K1 (G):** When both G cards are split (one in positions 1–3, one in 4–6), the rightmost G card moves to position 6, and the card originally at position 6 moves to the position of the left G card.  
  *Evidence:* Trajectory H12, Step 1: `["G89","B84","R69","G10","B10","R1"]` → `["G89","B84","R69","R1","B10","G10"]` (G10 at pos4 → pos6; R1 at pos6 → pos4).

- **K3 (R):** When both R cards are split (e.g., pos3 and pos4), the right R card moves to pos5. When both R cards are in the right half (pos4–6), the rightmost R card moves to pos6.  
  *Evidence:* Trajectory H12, Steps 2–4:  
  - Step 2: R cards at pos3 and pos4 → moved to pos4 and pos5.  
  - Step 3: R cards at pos4 and pos5 → moved to pos4 and pos6.  
  - Step 4: R cards at pos4 and pos6 → moved to pos5 and pos6.

- **K2 (B):** When both B cards are split (e.g., pos3 and pos4), the B cards shift left by one position (pos3→pos2, pos4→pos3), and the card at pos1 swaps with the card at pos2.  
  *Evidence:* Trajectory H12, Step 5: `["G10","G89","B84","B10","R69","R1"]` → `["G89","B84","B10","R69","R1","G10"]` (pos1: G10 ↔ pos2: G89; B84 at pos3 → pos2; B10 at pos4 → pos3).

**Applicability:**  
- These rules apply to the observed cases in H12. However, they are derived from a single trajectory and may not generalize to all scenarios. For example, the exact rearrangement for SPLIT cases (e.g., K3 with R cards in pos3 and pos6) is not tested here.

**Unresolved Cases:**  
- The rule for K3 when both R cards are in the left half (BOTH_LEFT) is untested.  
- The rule for K1 when both G cards are in the right half (BOTH_RIGHT) is untested.  
- No evidence confirms whether the same key applies the same rule across all instances of the same branch (e.g., K3 with SPLIT always swaps R cards to the right).  

**Conclusion:**  
Use the observed rules for K1, K2, and K3 in their respective split and right-half cases, but avoid assuming they are universal without further testing.
