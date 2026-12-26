---
name: state-prediction-q01-h02
description: |
  Skill: Card Swap by Color and Position
---

### Skill: Card Swap by Color and Position

**Rules:**
1. **K1 (R):** When pressed, swap the two **R** cards if they are both in the **first half** (positions 1–3).  
2. **K2 (B):** When pressed, swap the two **B** cards if they are both in the **second half** (positions 4–6).  
3. **K3 (G):** When pressed, swap the two **G** cards if they are both in the **second half** (positions 4–6).  

**Applicability:**
- **K1** swaps R cards in the first half (e.g., step 1: R44 ↔ R61).  
- **K3** swaps G cards in the second half (e.g., step 2: G72 ↔ G61).  
- **K2** swaps B cards in the second half (e.g., step 4: B12 ↔ B79).  

**Unresolved Cases:**
- **K2** behavior in step 3 (B79 moved to front) contradicts the rule (B cards in second half → swap). This suggests an alternative rule (e.g., move first B to front if in second half), but evidence is insufficient to confirm.  
- **K3** in step 2 (G cards split → swapped to second half) may imply a rule to move split G cards to the second half, but this is not explicitly defined.  

**Evidence:**
- Trajectory H02 confirms that **K1** and **K3** swap cards in the second half when both are present.  
- **K2** swaps B cards in the second half (step 4), but step 3 shows an unexpected move, indicating a possible alternative rule.  

**Conclusion:**  
The skill is supported by the majority of steps, but **K2** and **K3** have ambiguous behavior in split cases. Further evidence is needed to resolve these exceptions.
