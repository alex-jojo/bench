---
name: state-prediction-q09-h07
description: |
  Skill: Apply color-specific card movement rules using position-based case detection
---

# Skill: Rearrangement Rules for Keys K1, K2, K3

## Purpose
Apply color-specific card movement rules for K1 (Red), K2 (Blue), and K3 (Green) using a shared position-based framework.

## When to Use
When executing rearrangement actions for specific keys based on card position cases (split, both-left, both-right).

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (R, B, or G)
- Case type (split, both-left, both-right)

## Workflow
1. [reuse skill: position-based-rearrangement | when: determine case | provides: case identification]
2. **K1 (Red, R)**:  
   - **Case: SPLIT** (one R card in left half, one in right half)  
     - **Rule**: Swap the two R cards.  
     - **Example**: Trajectory step 3 (before: `R6` at 1, `R73` at 4 → after: `R73` at 1, `R6` at 2).  

3. **K2 (Blue, B)**:  
   - **Case: SPLIT** (one B card in left half, one in right half)  
     - **Rule**: Swap positions 1 and 5.  
     - **Example**: Trajectory steps 1 and 5 (before: positions 3 and 6 → after: positions 1 and 5 swapped).  

4. **K3 (Green, G)**:  
   - **Case: BOTH_RIGHT** (both G cards in positions 4–6)  
     - **Rule**: Swap position 4 (right half) with position 3 (left half).  
     - **Example**: Trajectory step 2 (before: G97 at 4, G59 at 5 → after: G97 at 2, B15 at 4).  

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to position-based rules for the identified case and color-specific logic.
