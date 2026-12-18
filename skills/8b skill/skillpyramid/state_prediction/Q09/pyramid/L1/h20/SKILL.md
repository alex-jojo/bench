---
name: state-prediction-q09-h20
description: |
  Apply color-specific card movement rules using the position-based case detection framework for K1, K2, and K3
---

### Skill: Color-specific Card Movement Rules

**Supported Rules:**
1. **K2 (B) - BOTH_RIGHT:**  
   When both B cards are in positions 4–6, pressing K2 rotates the first three positions **clockwise**.  
   - *Example:* Initial queue `["G59","R73","G97","B15","R6","B53"]` → after K2 press: `["G97","G59","R73","B15","R6","B53"]` (first three positions rotated).  
   - *Second press:* `["G97","G59","R73","B15","R6","B53"]` → `["R73","G97","G59","B15","R6","B53"]` (rotated again).  

2. **K1 (R) - SPLIT:**  
   When one R card is in the left half (positions 1–3) and one in the right half (positions 4–6), pressing K1 moves the **left R card one position to the right**.  
   - *Example:* Before `["R73","G97","G59","B15","R6","B53"]` (R at 1 and 5) → after K1 press: `["B15","R73","G97","G59","R6","B53"]` (R at 2).  
   - *Second press:* Before `["B15","R73","G97","G59","R6","B53"]` (R at 2 and 5) → after K1 press: `["G59","B15","R73","G97","R6","B53"]` (R at 3).  

3. **K3 (G) - SPLIT:**  
   When one G card is in the left half (positions 1–3) and one in the right half (positions 4–6), pressing K3 moves the **right G card to position 3**.  
   - *Example:* Before `["G59","B15","R73","G97","R6","B53"]` (G at 1 and 4) → after K3 press: `["G59","B15","G97","R6","B53","R73"]` (G at 1 and 3).  

**Unresolved Cases:**  
- **K2 (B) - BOTH_LEFT:** No evidence provided.  
- **K3 (G) - BOTH_LEFT or BOTH_RIGHT:** No evidence provided.  
- **K1 (R) - BOTH_LEFT or BOTH_RIGHT:** No evidence provided.  

**Observations:**  
- The terminal reward is **0**, indicating the goal was not reached within the budget.  
- The trajectory includes correct individual steps (e.g., K2's rotation, K1's R card movement, K3's G card movement), but the overall sequence failed to achieve the target.  

**Caveats:**  
- Rules are inferred from the given steps and may not generalize to all scenarios.  
- The same rule applies consistently for the same key and case (e.g., K2's BOTH_RIGHT always rotates the first three positions).  

**Trajectory ID:** H20, **Steps:** 1–5.

[reuse skill: position-based-rearrangement | when: identify position cases | provides: general position-based case detection]

## Purpose
Apply color-specific card movement rules using the position-based case detection framework for K1, K2, and K3.

## When to Use
When executing rearrangement actions for K1 (R), K2 (B), or K3 (G) based on their position cases.

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Target color (R, B, or G)
- Identified position case (split, both-left, both-right)

## Workflow
1. Use the [reuse skill: position-based-rearrangement | when: identify position cases | provides: general position-based case detection] framework to determine the position case (split, both-left, both-right) for the target color.
2. Apply movement rules based on the identified case:
   - For K2 (B) - BOTH_RIGHT: Rotate first three positions clockwise
   - For K1 (R) - SPLIT: Move left R card one position right
   - For K3 (G) - SPLIT: Move right G card to position 3
3. Execute position swaps according to specific color rules

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and key.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to color-specific rules for the identified position case.
