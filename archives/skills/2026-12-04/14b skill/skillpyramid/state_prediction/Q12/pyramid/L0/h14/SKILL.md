---
name: state-prediction-q12-h14
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules:**
1. **K3 (R) - SPLIT Case:**  
   When both red cards are split between the left and right halves (positions 1–3 and 4–6), pressing **K3** swaps the right red card (in positions 4–6) with the card immediately to its left.  
   - Example: In trajectory **H14**, step 1: R74 (position 5) swapped with B12 (position 4). Step 4: R74 (position 6) swapped with G65 (position 5).

2. **K2 (G) - BOTH_LEFT Case:**  
   When both green cards are in the left half (positions 1–3), pressing **K2** moves the second green card (position 2) to the end (position 6), shifting other cards left.  
   - Example: In trajectory **H14**, step 2: G65 (position 2) moved to position 6, and G41 (position 1) remained at position 1.

3. **K1 (B) - BOTH_RIGHT Case:**  
   When both blue cards are in the right half (positions 4–6), pressing **K1** swaps the left blue card (position 4) with position 3, and the right blue card (position 5) with position 6.  
   - Example: In trajectory **H14**, step 3: B6 (position 4) swapped with R74 (position 3), and B12 (position 5) swapped with G65 (position 6).

**Unresolved Cases:**  
- **K1 (B) - SPLIT Case:** Not tested in this trajectory (e.g., blue cards in positions 3 and 6).  
- **K2 (G) - SPLIT or BOTH_RIGHT Cases:** Not tested (e.g., green cards split or in the right half).  
- **K3 (R) - BOTH_LEFT or BOTH_RIGHT Cases:** Not tested (e.g., red cards both in left or right halves).

**Applicability:**  
The rules above apply to the observed cases in **H14**. Other cases require further testing. A single trajectory cannot confirm universal rules, but these observations provide a starting point for future actions.
