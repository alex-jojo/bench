---
name: state-prediction-q12-h04
description: |
  Skill: Color-Specific Swapping with Position-Based Rules
---

### Skill: Color-Specific Swapping with Position-Based Rules  
**Rules:**  
1. **K1 (Blue):** Swaps the two blue cards if they are in the **first half** (positions 1-3) using `BOTH_LEFT`. If split, swaps one to the first half and one to the second.  
2. **K2 (Green):** Swaps the two green cards if they are in the **second half** (positions 4-6) using `BOTH_RIGHT`. If split, swaps one to the second half and one to the first.  
3. **K3 (Red):** Swaps the two red cards if they are **split** (one in each half) using `SPLIT`. If both in the same half, swaps them within that half.  

**Applicability:**  
- **K1 (Blue):** Observed in step 1 (BOTH_LEFT). Initial blue cards (B87, B79) at positions 1 and 3 were swapped, but the red cards (R56, R68) also swapped. This suggests the rule might involve swapping the two cards of the color **and** the other color's cards, but this is **untested**.  
- **K2 (Green):** Observed in step 3 (BOTH_RIGHT). Green cards (G8, G5) at positions 5 and 6 were swapped.  
- **K3 (Red):** Observed in steps 2, 4, 5, 6, 7. Red cards were swapped in split or same-half configurations.  

**Unresolved Cases:**  
- The effect of K1 (Blue) in step 1 appears to involve swapping red cards, which is **not explained by the current rules**. This could indicate an untested interaction or a misinterpretation of the swapping logic.  
- The terminal reward of 0 suggests the sequence failed to reach the goal, but the exact cause (e.g., incorrect swaps, insufficient steps) remains **unresolved**.  

**Citations:**  
- Step 1 (K1): Blue cards in BOTH_LEFT, but red cards swapped.  
- Step 3 (K2): Green cards in BOTH_RIGHT.  
- Steps 2, 4, 5, 6, 7 (K3): Red cards in SPLIT or same-half configurations.  

This skill is applicable for future tasks but requires validation for edge cases like K1's unexpected red card swaps.
