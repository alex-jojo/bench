---
name: state-prediction-q11-h08
description: |
  Skill: Color-Specific Rearrangement Based on Positional Cases (uses atomic color-position-swap)
---

## Skill: Color-Specific Rearrangement Based on Positional Cases (uses atomic color-position-swap)

**Supported Rules:**
- **BOTH_LEFT (Key Press):** [reuse skill: color-position-swap | when: K1/R in BOTH_LEFT | provides: swap R cards to right half]  
- **BOTH_RIGHT (Key Press):** [reuse skill: color-position-swap | when: K2/G in BOTH_RIGHT | provides: swap G cards to left half]  
- **SPLIT (Key Press):** [reuse skill: color-position-swap | when: K3/B in SPLIT | provides: swap B cards between halves]  

**Applicability:**
- The rules apply consistently for the same key and case (e.g., K1 in BOTH_LEFT always triggers R card swapping).  
- The trajectory confirms that pressing K3 (B) in SPLIT case swaps B cards with R cards in the left half to achieve the goal.  

**Unresolved Cases:**
- The exact opposite color swapped depends on the key and case, but the evidence does not clarify all scenarios (e.g., K1 in BOTH_LEFT swaps R with B or G?).  

**Evidence:**
- Trajectory H08 shows that pressing K1 (R) in BOTH_LEFT swaps R with non-R cards in the right half (positions 4-6).  
- Pressing K2 (G) in BOTH_RIGHT swaps G with non-G cards in the left half (positions 1-3).  
- Pressing K3 (B) in SPLIT swaps B with R in the left half to reach the goal.  

**Note:** This skill delegates to the atomic `color-position-swap` skill for core operations while retaining task-specific color-key mappings (K1/R, K2/G, K3/B).
