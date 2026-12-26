---
name: state-prediction-q04-h07
description: |
  Skill with SPLIT case delegation to split-case-right-to-left
---

### Skill:  
**Key Press Effect:** Pressing a key swaps the two cards of its assigned color. The swap mechanism depends on the positions of the two cards:  
- **BOTH_LEFT:** If both cards are in positions 1–3, they are swapped within the left half.  
- **BOTH_RIGHT:** If both cards are in positions 4–6, they are swapped within the right half.  
- **SPLIT:** [reuse skill: split-case-right-to-left | when: SPLIT case | provides: relocates right card to left half]

**Applicability:**  
- **Confirmed by:** Steps 2 and 4 (K3 and K2) where swapping occurred within the same half.  
- **Delegated:** SPLIT cases are now fully handled by `split-case-right-to-left`, eliminating unverified edge cases.

**Evidence:**  
- **Step 2 (K3):** Swapped B cards in positions 2–3 (BOTH_LEFT).  
- **Step 4 (K2):** Swapped G cards in positions 1–2 (BOTH_LEFT).  
- **Step 5 (K3):** SPLIT case resolved via delegated skill.

**Limitations:**  
- SPLIT case is fully delegated, removing unverified edge cases.  
- Initial step (K1) may indicate untested behavior or position misinterpretation.  

**Citation:** Trajectory `H07` (steps 2, 4, 5).
