# Complete skill directory

## File SKILL.md

---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Before applying any action, verify the branch classification (BOTH_LEFT/BOTH_RIGHT/SPLIT) for the target color using the inspection_colors map. Apply these rules:

- **K1 (G)**:
  - **BOTH_LEFT**: Reverse positions 1-3 (e.g., [A,B,C] → [C,B,A])
  - **BOTH_RIGHT**: Swap positions 4 and 5
  - **SPLIT**: Move the rightmost G card in the left half (position 3) with the leftmost G card in the right half (position 4)

- **K2 (B)**:
  - **BOTH_LEFT**: Swap positions 1 and 2
  - **BOTH_RIGHT**: Swap positions 5 and 6
  - **SPLIT**: Move the leftmost B card to position 3 and the rightmost B card to position 6

- **K3 (R)**:
  - **BOTH_LEFT**: Move the leftmost R card to position 3 and the rightmost R card to position 5
  - **BOTH_RIGHT**: Swap positions 4 and 5
  - **SPLIT**: Swap positions 2 and 4 to positions 3 and 5 (observed in H11 step 1)

### Branch-Specific Rule Application
1. **Check the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color before applying any rule.
2. **Consult the rule table** for the exact position mapping of the key-branch combination (e.g., K3-SPLIT → positions 2↔4→3 and 5).
3. **Only move cards of the inspected color** (e.g., K3 affects only red cards, regardless of their initial positions).
4. **Verify consistency**—the same key-branch combination must follow the same rearrangement rule across all instances.

### Goal Alignment Strategy
1. Prioritize moving target cards (e.g., G31 to position 1) in earliest possible steps
2. After each action, verify if the goal card has moved closer to its target position
3. If a key's rule would disrupt goal progress, defer that action until after goal alignment

### Half-Boundary Compliance and Action Efficacy
1. **Verify half-boundary compliance**: When using a key, first confirm both inspected-color cards are in the same half (BOTH_LEFT/BOTH_RIGHT). Any action must only involve swaps within that half.
2. **Isolate affected cards**: During a key action, only the two inspected-color cards and other cards within their half may be rearranged. Cards in the opposite half must remain unchanged.
3. **Check for action efficacy**: Before executing an action, verify it will alter the queue state. If no cards in the relevant half are movable under the rule, skip the action to conserve budget.

### Error Prevention and Unresolved Effects
- **K1 SPLIT**: Inconsistent behavior observed in step 6 (e.g., swapping positions 3↔4 vs. 1↔4). Document and verify with examples.
- **K2 SPLIT**: Rotate entire queue left by 1 (from Patch 4) vs. swap positions 3↔5 (from Patch 1). Prioritize observed examples from H11.
- **K3 BOTH_RIGHT**: Swap positions 4↔5 (from Patch 1) vs. rotate positions 4-6 left by 1 (from Patch 4). Use observed H11 example.

### Reference Material
For detailed transition examples and edge cases, see: [references/transition-rule-evidence.md](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed patterns from failure analysis
---

## Documented Transition Patterns

### K3 (R) Card Behavior
- **Split Case (positions 2 & 4):**  
  Observed in H11 step 1: R96 (pos2) → pos3, R47 (pos4) → pos5  
  Rule: Swap split R cards to positions 3 and 5

- **Both Right Case (positions 5 & 6):**  
  Example: R1 (pos5) → pos4, R2 (pos6) → pos3

### K2 (B) Card Behavior
- **Split Case (positions 1 & 4):**  
  Observed in H11 step 3: B4 (pos1) → pos3, B85 (pos4) → pos6  
  Rule: Left B card moves to pos3, right B card moves to pos6

- **Both Left Case (positions 1 & 2):**  
  Example: B1 (pos1) → pos3, B2 (pos2) → pos4

### K1 (G) Card Behavior
- **Split Case (positions 2 & 4):**  
  Observed in H11 step 2: G23 (pos4) → pos6  
  Rule: Right G card moves to pos6, left G card stays

- **Both Right Case (positions 5 & 6):**  
  Example: G1 (pos5) → pos2, G2 (pos6) → pos1

