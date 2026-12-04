---
name: state-prediction-q07-h09
description: |
  Provisional Skill for Instance Q07 (delegates to color-positional-rearrangement)
---

### Provisional Skill for Instance Q07

**Supported Rules:**  
- **K1 (B)**: Applies case-specific rearrangements observed in H09 (e.g., SPLIT → positions 4 and 6).  
- **K2 (R)**: Applies case-specific rearrangements observed in H09 (e.g., SPLIT → positions 1 and 5).  
- **K3 (G)**: Applies case-specific rearrangements observed in H09 (e.g., SPLIT → positions 3 and 6).  

**Applicability:**  
These rules apply when the inspected color’s cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The exact rearrangement is determined by the `color-positional-rearrangement` skill based on the case.  

**Unresolved Cases:**  
- **K2 (R) with SPLIT** (e.g., positions 1 and 4) may involve a different pattern than observed.  
- **K2 (R) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  
- **K3 (G) with BOTH_LEFT** or **BOTH_RIGHT** is untested.  

**Evidence from H09:**  
- Step 1: K3 (G) SPLIT → positions 3 and 6 swapped.  
- Step 2: K1 (B) SPLIT → positions 4 and 6 swapped.  
- Step 3: K2 (R) SPLIT (positions 1 and 5) → R cards moved to front.  
- Step 4: K1 (B) BOTH_RIGHT → positions 2 and 3 swapped.  
- Step 5: K2 (R) SPLIT (positions 1 and 4) → R16 moved to position 2, R19 to 5.  

**Note:** These rules are provisional and derived from a single trajectory. Alternative explanations (e.g., position-specific swaps) remain possible for untested cases.

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine their spatial distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. [reuse skill: color-positional-rearrangement | when: color distribution case detected | provides: case-specific queue transformation]

## Verification
- Confirm the spatial distribution was correctly identified.
- Validate that the rearrangement rule for the detected case was applied.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
