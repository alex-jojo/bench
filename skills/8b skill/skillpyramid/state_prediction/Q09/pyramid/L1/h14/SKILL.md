---
name: state-prediction-q09-h14
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3 with position-based reuse
---

### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**
1. **K1 (Red, R):**
   - **BOTH_RIGHT:** Shift both R cards left by one position.  
     *Example:* If R cards are at positions 4 and 6 → move to 3 and 5.  
     *Example:* If R cards are at 5 and 6 → move to 4 and 5.  
     *Applicability:* Confirmed in steps 2 and 5 of trajectory H14.

2. **K2 (Blue, B):**
   - **SPLIT:** Move the left B card to the fifth position of the right half (position 5), leaving the right B in place.  
     *Example:* If B cards are at positions 1 and 4 → move left B to position 5.  
     *Unresolved:* In step 5 of trajectory H14, B cards at positions 3 and 4 (SPLIT) remained unchanged. This suggests the rule may depend on additional context (e.g., card IDs or prior steps), which is not fully captured here.

3. **K3 (Green, G):**
   - **SPLIT:** Move the right G card to the third position of the left half (position 3).  
     *Example:* If G cards are at positions 1 and 4 → move right G to position 3.  
     *Example:* If G cards are at positions 2 and 6 → move right G to position 5 (second half).  
     *Unresolved:* The second example (positions 2 and 6) deviates from the first pattern, indicating potential variability in the rule or unobserved conditions.

**Unresolved Cases:**
- **K2 (SPLIT):** The rule for moving the left B card to position 5 is inconsistent in step 5 of trajectory H14. This may require additional data or constraints to clarify.
- **K3 (SPLIT):** The rule for positioning the right G card depends on whether it moves to the left or right half, which may depend on other factors not observed in the provided trajectory.

**Observations:**
- The terminal reward (reward=1) confirms the sequence of steps achieved the goal.  
- The rules for K1 and K2 are partially validated by the trajectory, while K3’s rules show partial consistency with untested scenarios.  
- No rule applies to **BOTH_LEFT** for any key, as no such case was observed in the trajectory.  

**Citations:**
- Trajectory H14: Steps 2 (K1), 5 (K1), 3 (K2), and 4 (K3) provide direct evidence for the rules.  
- Unresolved cases are inferred from gaps in observed data.

## Workflow
1. [reuse skill: position-based-rearrangement | when: identifying card position cases | provides: general position-based movement logic]  
2. Apply color-specific movement rules based on the identified case type:  
   - For K1 (R): Execute BOTH_RIGHT rule (shift both cards left by one position).  
   - For K2 (B): Execute SPLIT rule (move left B to position 5).  
   - For K3 (G): Execute SPLIT rule (move right G to position 3).  
3. Verify that the queue matches the expected rearrangement for the identified case.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills  
- Always apply the same rule for a given key and case  
- Actions that leave the queue unchanged still cost an action  
- Reuse of position-based-rearrangement ensures consistency with shared position logic  

## Output
Rearranged queue with cards moved according to position-based rules for the identified case, with color-specific adjustments applied for K1, K2, and K3.
