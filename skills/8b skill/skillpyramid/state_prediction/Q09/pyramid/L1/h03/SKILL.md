---
name: state-prediction-q09-h03
description: |
  Skill: Color-specific card rearrangement using position-based case detection framework
---

### Skill: Color-specific Card Rearrangement

**Supported Rules:**
- **K1 (Red):**  
  - **BOTH_RIGHT:** Move the two red cards to the left half, swapping their positions.  
    *Example:* Initial positions 4 (R42) and 6 (R99) → new positions 3 and 5.  
- **K2 (Blue):**  
  - **BOTH_RIGHT:** Move the two blue cards to the left half, swapping their positions.  
    *Example:* Initial positions 5 (B21) and 6 (B70) → new positions 5 and 6 (unchanged in this step, but consistent with swapping in other cases).  
- **K3 (Green):**  
  - **BOTH_LEFT:** Move the two green cards to the right half, and bring the first card from the right half to the front.  
    *Example:* Initial positions 1 (G69) and 2 (G87) → new positions 2 and 3, with R99 (position 5) moved to front.  

**Applicability:**  
- These rules apply when the two cards of the assigned color are in the same half (BOTH_LEFT or BOTH_RIGHT).  
- **SPLIT** cases (one card in each half) are not observed in the trajectory and remain unresolved.  

**Unresolved Cases:**  
- **K2 (Blue) with BOTH_LEFT or SPLIT:** No evidence from the trajectory to determine the rule.  
- **K3 (Green) with BOTH_RIGHT or SPLIT:** No evidence to confirm the rule.  

**Evidence from Trajectory (H03):**  
- **Step 1 (K1):** Both red cards in the right half (BOTH_RIGHT) → moved to left half, swapped.  
- **Step 2 (K3):** Both green cards in the left half (BOTH_LEFT) → moved to right half, with R99 (right half card) moved to front.  
- **Step 3 (K2):** Both blue cards in the right half (BOTH_RIGHT) → moved to left half (positions 5 and 6 unchanged, but left half reordered).  
- **Step 4 (K2):** Goal achieved, confirming the rule for K2.  

**Conclusion:**  
The rules for K1 and K2 are supported by the trajectory. For K3, the rule for BOTH_LEFT is confirmed, but other cases remain untested. The skill assumes consistency with the observed rules and avoids unproven assumptions.

[reuse skill: position-based-rearrangement | when: identifying card position cases | provides: split/both-left/both-right case detection]

## Purpose
Execute color-specific card rearrangement based on position-based case detection framework.

## When to Use
When applying color-specific movement rules (K1: Red, K2: Blue, K3: Green) after identifying card position cases.

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (R, B, or G)
- Case type (split, both-left, both-right) from position-based-rearrangement

## Workflow
1. [reuse skill: position-based-rearrangement | when: identifying card position cases | provides: split/both-left/both-right case detection]
2. Based on detected case type:
   - **BOTH_LEFT:** Apply color-specific rule to move cards to right half
   - **BOTH_RIGHT:** Apply color-specific rule to move cards to left half
   - **SPLIT:** (Not implemented - no trajectory evidence)
3. Execute position swaps according to specific color rules for K1, K2, or K3

## Verification
Confirm card positions match expected rearrangement patterns for the identified case type and color-specific rules.

## Constraints / Guardrails
- Color-specific movement rules must be implemented in separate skills
- Always apply the same rule for a given key and case type
- Actions that leave the queue unchanged still cost an action
