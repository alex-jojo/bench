---
name: state-prediction-q09-h18
description: |
  Skill: Color-specific card movement rules using position-based case detection
---

### Skill: Color-specific Card Movement Rules

**Supported Rules:**

1. **Key K1 (Color: Red):**
   - **BOTH_LEFT:** Swap the rightmost Red card with the rightmost card in the right half (positions 4–6).
     - *Example:* In step 1, R85 (position 3) swapped with B17 (position 6).
   - **SPLIT:** Move the left Red card to position 4.
     - *Example:* In step 4, R49 (position 3) moved to position 4.
   - *Unresolved:* Behavior for SPLIT cases involving other card positions may vary.

2. **Key K2 (Color: Blue):**
   - **BOTH_LEFT:** Swap the rightmost Blue card with the card in position 2.
     - *Example:* In step 3, B17 (position 3) swapped with G44 (position 2).
   - *Unresolved:* Rules for SPLIT or other cases (e.g., mixed positions) are not fully established.

3. **Key K3 (Color: Green):**
   - **BOTH_RIGHT:** Swap the leftmost Green card with the leftmost Red card in the left half (positions 1–3).
     - *Example:* In step 2, G44 (position 4) swapped with R49 (position 2).
   - *Unresolved:* Behavior for SPLIT cases or other configurations requires further observation.

**Observations:**
- The rules are consistent with the recorded steps (H18) and terminal reward (goal achieved within budget).
- Untested possibilities (e.g., SPLIT cases for K1 or K2) may require additional evidence.
- The skill assumes the rules apply consistently for the same key and case, as per the problem's constraints.

[reuse skill: position-based-rearrangement | when: identifying card position cases | provides: general position-based movement framework]

## Purpose
Apply color-specific card movement rules after identifying position cases (split, both-left, both-right) using a shared framework.

## When to Use
When executing color-specific rearrangement actions for K1 (Red), K2 (Blue), or K3 (Green) based on card position cases.

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (R, B, or G)
- Case type (split, both-left, both-right) determined by position-based-rearrangement

## Workflow
1. [reuse skill: position-based-rearrangement | when: identifying card position cases | provides: general position-based movement framework]
2. Apply movement rules based on case type:
   - Split: Move left card to next position in right half, right card to left half
   - Both-left: Move right card to right half
   - Both-right: Move left card to left half
3. Execute position swaps according to specific color rules (e.g., K1 swaps rightmost Red with right half, K3 swaps leftmost Green with left half Red).

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to color-specific rules for the identified position case.
