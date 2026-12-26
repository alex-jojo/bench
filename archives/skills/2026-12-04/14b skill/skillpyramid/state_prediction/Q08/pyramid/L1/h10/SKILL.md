---
name: state-prediction-q08-h10
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

### Provisional Skill for Instance Q08

**Observed Rules:**
1. **K1 (G):**  
   - *When both G cards are in the left half (positions 1–3), pressing K1 moves the rightmost G to the end (position 6).*  
   - **Example:** In `H10`, G58 (pos 2) and G77 (pos 3) → G77 moved to pos 6 after K1.

2. **K2 (R):**  
   - *When both R cards are in the right half (positions 4–6), pressing K2 swaps them and moves them to positions 3 and 4.*  
   - **Examples:**  
     - In `H10`, R64 (pos 5) and R63 (pos 6) → swapped to positions 3 and 4 after K2.  
     - Later, R63 (pos 4) and R64 (pos 5) → swapped to positions 3 and 4 after K2.  

3. **K3 (B):**  
   - *When both B cards are split (one in left half, one in right half), pressing K3 moves the rightmost B to the end (position 6).*  
   - **Example:** In `H10`, B30 (pos 1) and B73 (pos 5) → B73 moved to pos 6 after K3.

**Applicability:**  
- These rules apply to the observed cases in trajectory `H10`.  
- **Unresolved Cases:**  
  - Effects of K1 when G cards are split (e.g., one in left, one in right).  
  - Effects of K2 when R cards are split.  
  - Effects of K3 when both B cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Evidence:**  
- Trajectory `H10` confirms the above rules. No conflicting observations.  
- Other possibilities (e.g., K1 on split Gs) remain untested.  

## Purpose
Execute key presses (K1, K2, K3) based on observed position-specific rules for instance Q08, delegating inspection and configuration analysis to the `color-position-inspection-and-action` atomic skill.

## When to Use
Use when executing key presses in instance Q08, where specific position-based rules govern card movement/swapping.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Predefined instance-specific rules for each key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) as observed in H10

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining key press action based on card positions | provides: configuration-based rule application]
2. Apply the instance-specific rule for the key and configuration:
   - K1 (G): 
     - BOTH_LEFT → move rightmost G to position 6
     - (SPLIT/BOTH_RIGHT rules unresolved)
   - K2 (R): 
     - BOTH_RIGHT → swap and move to positions 3 and 4
     - (SPLIT rules unresolved)
   - K3 (B): 
     - SPLIT → move rightmost B to position 6
     - (BOTH_LEFT/BOTH_RIGHT rules unresolved)

## Verification
- Confirm the atomic inspection skill correctly identified the card pair and configuration.
- Verify the instance-specific rule for the key/configuration was applied as observed in H10.
- Ensure unresolved cases are explicitly avoided unless validated.

## Constraints / Guardrails
- Only apply rules explicitly validated in H10 (marked as unresolved cases are off-limits).
- Instance-specific rules must be maintained as external parameters to the atomic inspection skill.
- No assumptions about untested configurations (e.g., K1 on split Gs).

## Output
- Executed key press action (card movement or swap) based on observed position-specific rules for instance Q08.
