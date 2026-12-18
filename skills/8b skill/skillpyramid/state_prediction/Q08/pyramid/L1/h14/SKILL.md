---
name: state-prediction-q08-h14
description: |
  Skill: Key-Specific Rearrangement Rules Using Position-Based Logic
---

## Skill: Key-Specific Rearrangement Rules Using Position-Based Rearrangement

### Supported Rules
- **K3 (B)**: When both B cards are in the **right half** (positions 4-6), the action swaps the two B cards with the first two cards in the left half (positions 1-3).  
  - *Example*: Initial state: `["R51","G25","R99","B16","G11","B89"]` → After K3 press: `["R99","R51","G25","B16","G11","B89"]` (B16 and B89 swapped with R51 and R99).  
  - *Unresolved*: If both B cards are in the left half, the rule is untested.

- **K2 (R)**: When both R cards are in the **left half** (positions 1-3), the action moves the R cards to the right by one position, swapping with the third card.  
  - *Example*: Initial state: `["R99","R51","G25","B16","G11","B89"]` → After K2 press: `["B16","R99","R51","G25","G11","B89"]` (R cards shift right, B16 moves to position 1).  
  - *Unresolved*: If R cards are split or both in the right half, the rule is untested.

- **K1 (G)**: When both G cards are in the **right half** (positions 4-6), the action moves one G card to the left half.  
  - *Example*: Initial state: `["B16","R99","R51","G25","G11","B89"]` → After K1 press: `["G11","B16","R99","R51","G25","B89"]` (G11 moves to position 1).  
  - When G cards are **split** (one in each half), the action moves the left G card to the right half.  
  - *Example*: Initial state: `["G11","B16","R99","R51","G25","B89"]` → After K1 press: `["R51","B16","R99","G11","G25","B89"]` (G11 moves to position 4).  
  - *Unresolved*: If both G cards are in the left half, the rule is untested.

### Observations
- **K3** and **K2** actions alter the queue by swapping or shifting cards, but their behavior in untested cases (e.g., both cards in the left half) remains unknown.  
- **K1** consistently moves G cards between halves based on their initial positions, but its behavior when both G cards are in the left half is unconfirmed.  
- The terminal reward of 0 indicates the goal state was not achieved within the budget, but this does not invalidate the observed rules.  
- All steps in the trajectory are valid, and the rules apply to the recorded conditions.  

### Unresolved Cases
- **K3 (B)**: Behavior when both B cards are in the left half.  
- **K2 (R)**: Behavior when R cards are split or both in the right half.  
- **K1 (G)**: Behavior when both G cards are in the left half.  

### Applicability
These rules are applicable to the recorded conditions in the trajectory. Alternative explanations (e.g., different rearrangement logic) are not ruled out but are not supported by the evidence.  

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. Based on the determined case (BOTH_LEFT/BOTH_RIGHT/SPLIT) and key-specific rules, apply the transformation:
   - **K3 (B)**: If BOTH_RIGHT, swap B cards with first two of left half.
   - **K2 (R)**: If BOTH_LEFT, shift R cards right by one position.
   - **K1 (G)**: If BOTH_RIGHT, move one G card to left half; if SPLIT, move left G card to right half.
