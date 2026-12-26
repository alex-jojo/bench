---
name: state-prediction-q08-h12
description: |
  Applies color-based rearrangement rules using position-case detection
---

### Provisional Skill: Color-Based Rearrangement Rules

**Supported Rules:**
1. **Split Case (One card in first half, one in second half):**  
   - **Key K1 (Green):** [reuse skill: detect-position-case-and-move | when: split case for G | provides: position-based movement]  
   - **Key K2 (Red):** [reuse skill: detect-position-case-and-move | when: split case for R | provides: position-based movement]  
   - **Key K3 (Blue):** [reuse skill: detect-position-case-and-move | when: split case for B | provides: position-based movement]  

2. **Both Left Case (Both cards in positions 1–3):**  
   - **Key K3 (Blue):** [reuse skill: detect-position-case-and-move | when: both-left for B | provides: position-based movement]  

3. **Both Right Case (Both cards in positions 4–6):**  
   - **Key K3 (Blue):** [reuse skill: detect-position-case-and-move | when: both-right for B | provides: position-based movement]  

**Applicability:**  
- The rules apply consistently for the same key and case (e.g., K1 in split case always uses the general movement logic).  
- The color inspection map (`K1: G`, `K2: R`, `K3: B`) determines which cards are affected.  

**Unresolved Cases:**  
- **Split Case for K1 (Green):** The observed effect in step 1 may not generalize to all split cases involving Green, as the final step (step 6) involved a different rearrangement.  
- **Split Case for K2 (Red):** The effect in step 2 may vary depending on the queue state.  
- **Both Left Case for K3 (Blue):** The rule in step 4 may not apply universally to all both-left scenarios.  

**Evidence:**  
- Trajectory `H12` confirms that pressing K1 in a split case triggers the general movement logic (step 1).  
- Pressing K2 in a split case (step 2) and K2 again in a different split case (step 5) may involve similar logic.  
- Pressing K3 in a both-left case (step 4) triggers the general movement logic.  

**Conclusion:**  
The skill delegates position-case detection and movement to the canonical `detect-position-case-and-move` skill, preserving task-specific key-color associations while reusing shared logic. Unresolved scenarios remain for specific key-color-case combinations.
