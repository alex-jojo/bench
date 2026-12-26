---
name: state-prediction-q03-h18
description: |
  Skill: Card Rearrangement via Key Presses
---

### Skill: Card Rearrangement via Key Presses

**Rules Supported:**
1. **BOTH_LEFT/BOTH_RIGHT Case:** Pressing a key associated with a color when both cards of that color are in the same half (BOTH_LEFT or BOTH_RIGHT) results in the cards being split between the halves (SPLIT).  
   - Example: In **H18**, pressing **K1 (Green)** when both Green cards were in the right half (positions 4 and 6) moved them to positions 3 and 5 (SPLIT).  
   - Example: Pressing **K3 (Blue)** when both Blue cards were in the left half (positions 1 and 4) moved them to positions 3 and 6 (SPLIT).  

2. **SPLIT Case:** Pressing a key when the cards are split (one in each half) moves them further left.  
   - Example: In **H18**, pressing **K3 (Blue)** when Blue cards were split (positions 3 and 6) moved them to positions 2 and 5.  
   - Example: Pressing **K3 (Blue)** again when split (positions 2 and 5) moved them to positions 1 and 4.  

**Applicability:**  
- **K1 (Green):** Works as described in BOTH_RIGHT → SPLIT.  
- **K3 (Blue):** Works in BOTH_LEFT/BOTH_RIGHT → SPLIT, and SPLIT → further left.  
- **K2 (Red):** No clear pattern observed in the trajectory, but may follow similar logic (e.g., moving cards left when split).  

**Unresolved Cases:**  
- **K2 (Red):** The trajectory does not provide sufficient evidence to confirm its behavior.  
- **Edge Cases:** If cards are at the boundary (e.g., position 3 for BOTH_LEFT), the exact movement (e.g., left/right) is unclear.  

**Evidence:**  
- Trajectory **H18** confirms the rules for **K1** and **K3** in both BOTH and SPLIT cases.  
- The terminal reward of **0** indicates the goal was not achieved within the budget, but the steps show valid intermediate rearrangements.  

**Alternative Explanations:**  
- The movement could involve swapping with adjacent cards, but the exact mechanism remains unverified.  
- The rules might vary for different key-color combinations (e.g., **K2** could behave differently).  

**Conclusion:**  
This skill supports using key presses to split cards between halves or shift them left when split, but further testing is needed for **K2** and edge cases.
