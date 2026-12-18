

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, and K3 in Instance Q06

## Application Procedure
1. **Before each press**, determine the color of the key (K1=G, K2=B, K3=R) and the **position distribution** of its cards:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in 1–3, one in 4–6
2. **Apply the corresponding rule** based on the key and position distribution.
3. **If the rule is unresolved**, prioritize the most frequently observed behavior from the trajectory (e.g., K2's SPLIT swaps positions 1 and 6).
4. **Track the queue** after each action to reach the goal state `["G64","B41","R42","G41","R98","B16"]` within the budget.

## Supported Rules

### **Key K1 (G)**
- **BOTH_LEFT**: Swap the two G cards with the two rightmost cards in the queue.
  - *Example*: `["G1","G2","R3","R4","R5","R6"]` → `["R3","R4","R5","G1","R6","G2"]`
- **BOTH_RIGHT**: Swap the two G cards with the two leftmost cards in the queue.
  - *Example*: `["R1","R2","R3","G4","G5","R6"]` → `["G4","G5","R1","R2","R3","R6"]`
- **SPLIT**: Swap the right G card with the card in position 6.
  - *Example*: `["G1","R2","R3","G4","R5","R6"]` → `["G1","R2","R3","G4","R5","G4"]` (G4 moves to 6, R6 to 4)

### **Key K2 (B)**
- **BOTH_LEFT**: Move both B cards to the right half (positions 4–6), swapping with adjacent cards.
  - *Example*: `["B1","B2","R3","R4","R5","R6"]` → `["R3","R4","R5","B1","R6","B2"]`
- **BOTH_RIGHT**: Swap the left B card with position 2, and the right B card with position 6.
  - *Example*: `["R1","R2","R3","B4","B5","R6"]` → `["R1","B4","R3","R2","B5","R6"]`
- **SPLIT**: Swap the left B card with position 1, and the right B card with position 5.
  - *Example*: `["B1","R2","R3","R4","B5","R6"]` → `["R2","R3","R4","R5","B5","R6"]` (B1 moves to 1, B5 to 5)

### **Key K3 (R)**
- **BOTH_LEFT**: Move both R cards to the right half (positions 4–6), swapping with adjacent cards.
  - *Example*: `["R1","R2","R3","R4","R5","R6"]` → `["R1","R2","R3","R5","R6","R4"]` (swap R4 and R6)
- **BOTH_RIGHT**: Swap the two R cards.
  - *Example*: `["R1","R2","R3","R4","R5","R6"]` → `["R1","R2","R3","R5","R4","R6"]` (swap R4 and R5)
- **SPLIT**: Swap the left R card with position 3, and the right R card with position 6.
  - *Example*: `["R1","R2","R3","R4","R5","R6"]` → `["R1","R2","R4","R3","R5","R6"]` (swap R3 and R4)

## Unresolved Cases
- **K1 (BOTH_LEFT)**: No evidence in trajectory; rules may vary.
- **K1 (SPLIT)**: Conflicting examples (e.g., H05 shows no change, H02 swaps 4 and 6).
- **K2 (BOTH_LEFT)**: Unobserved in trajectory; rules may differ.
- **K2 (SPLIT)**: Conflicting behavior (e.g., H04 swaps 1 and 6, H06 swaps 3 and 6).
- **K3 (BOTH_LEFT)**: No evidence in trajectory; rules may vary.
- **K3 (SPLIT)**: Conflicting examples (e.g., H05 swaps 3 and 6, H06 swaps 3 and 4).

## Observations
- **Terminal Reward (1)**: Achieved in H01, confirming the goal state `["G64","B41","R42","G41","R98","B16"]` is reachable.
- **Consistent Rules**: 
  - K2's SPLIT swaps positions 1 and 6 (H02, H04, H06).
  - K1's SPLIT swaps positions 4 and 6 (H01, H02, H03).
  - K3's SPLIT swaps positions 3 and 6 (H02, H05, H06).
- **Unresolved Rules**: 
  - K2's BOTH_LEFT and SPLIT behavior varies (H04 vs. H06).
  - K1's BOTH_LEFT and SPLIT behavior lacks consistent examples.

## Notes
- **Prioritize rules** with multiple observed examples (e.g., K2's SPLIT).
- **Avoid assumptions** for unresolved cases; test with different initial queues.
- **Track queue changes** after each action to ensure alignment with the goal state.
- **Budget constraints**: Exhausting actions without reaching the goal results in reward 0.
``` 

This skill synthesizes the most consistent rules from the sources, highlights unresolved ambiguities, and provides a clear decision framework for the agent.