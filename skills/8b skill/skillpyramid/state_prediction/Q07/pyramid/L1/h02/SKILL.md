---
name: state-prediction-q07-h02
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses with Case Handling
---

### Skill: Color-Based Rearrangement Rules for Key Presses with Case Handling

**Supported Rules:**
1. **K1 (Blue):**
   - **BOTH_LEFT (cards in positions 1–3):** Pressing K1 swaps the two blue cards with the third and fourth positions.  
     *Example:* In step 3, blue cards (positions 1 and 3) moved to positions 2 and 4.  
   - **SPLIT (cards in positions 2–4):** Pressing K1 swaps the two blue cards with the third and fifth positions.  
     *Example:* In step 5, blue cards (positions 3 and 4) moved to positions 3 and 4 (no change), but earlier steps suggest this rule may not fully apply.  

2. **K2 (Red):**
   - **SPLIT (cards in positions 2–4):** Pressing K2 swaps the two red cards with the first and fifth positions.  
     *Example:* In step 1, red cards (positions 2 and 4) moved to positions 1 and 5.  

3. **K3 (Green):**
   - **SPLIT (cards in positions 2–4):** Pressing K3 swaps the two green cards with the third and sixth positions.  
     *Example:* In step 2, green cards (positions 2 and 4) moved to positions 3 and 6.  

**Applicability:**  
These rules apply based on the observed trajectory (H02). They are consistent with the steps taken to reach the goal within the budget.  

**Unresolved Cases:**  
- **BOTH_RIGHT (cards in positions 4–6):** No examples exist in the trajectory to determine the rule for this case.  
- **Generalization:** The rules may not apply universally; further testing is required.  

**Evidence:**  
- Steps 1–6 demonstrate the effects of K1, K2, and K3 under split cases.  
- The terminal reward (1) confirms the sequence of actions led to the goal.  

**Caveats:**  
- The rules are provisional and derived from a single trajectory.  
- Other scenarios (e.g., BOTH_LEFT for K3) may require additional observations.

## Workflow
1. **Determine Target Color:** Use inspection_colors mapping to identify the target color for the pressed key (K1: Blue, K2: Red, K3: Green).  
2. **Classify Position Case:** [reuse skill: color-position-case-handling | when: color and queue state | provides: case classification and transformation]  
3. **Apply Transformation:** Execute the color-specific rule for the determined case (BOTH_LEFT, BOTH_RIGHT, or SPLIT) to modify the queue state.  

## Verification
- Confirm the case classification matches the observed card positions.  
- Validate the transformation aligns with the expected rules for the color and case.  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.
