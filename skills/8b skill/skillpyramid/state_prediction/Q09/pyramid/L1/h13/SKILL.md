---
name: state-prediction-q09-h13
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q09 with position-based logic reuse
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q09

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_RIGHT**: Move both red cards to positions 3 and 4 (left half).
  - **BOTH_LEFT** or **SPLIT**: Not tested in this trajectory.

- **K2 (Blue):**
  - **BOTH_LEFT**: Move the rightmost blue card to position 6.
  - **SPLIT**: Move the left blue card to the right half.
  - **BOTH_RIGHT**: Leave the queue unchanged.

- **K3 (Green):**
  - **BOTH_RIGHT**: Move the leftmost green card to position 2.
  - **BOTH_LEFT** or **SPLIT**: Not tested in this trajectory.

**Unresolved Cases:**
- **K1** in **BOTH_LEFT** or **SPLIT** scenarios (not tested in this trajectory).
- **K2** in **BOTH_LEFT** (only tested in step 2) or **SPLIT** (tested in step 4).
- **K3** in **BOTH_LEFT** (not tested) or **SPLIT** (not tested).

**Observations:**
- The terminal reward (1) confirms the goal state `["R68","G23","G89","R48","B47","B8"]` was achieved via the sequence of steps, validating the rules applied in each press.  
- Steps with unchanged queues (e.g., K2 in step 5) indicate that the rule for **BOTH_RIGHT** (for K2) is to leave the queue unaltered.  

**Caveats:**  
- This skill is based on the provided trajectory and does not account for untested scenarios.  
- Rules may vary if different initial conditions or key presses are used.

## Purpose
Apply color-specific card movement rules for keys K1, K2, K3 in Instance Q09, leveraging a shared position-based rearrangement framework.

## When to Use
When determining the rearrangement of cards based on their relative positions in the queue for specific keys (K1, K2, K3).

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (R, B, or G)
- Case type (split, both-left, both-right)

## Workflow
1. [reuse skill: position-based-rearrangement | when: determining position cases | provides: general rearrangement framework]
2. Apply color-specific movement rules based on the identified case type (split, both-left, both-right) for each key (K1, K2, K3):
   - **K1 (Red):**
     - **BOTH_RIGHT**: Move both red cards to positions 3 and 4 (left half).
     - **BOTH_LEFT** or **SPLIT**: Not tested in this trajectory.
   - **K2 (Blue):**
     - **BOTH_LEFT**: Move the rightmost blue card to position 6.
     - **SPLIT**: Move the left blue card to the right half.
     - **BOTH_RIGHT**: Leave the queue unchanged.
   - **K3 (Green):**
     - **BOTH_RIGHT**: Move the leftmost green card to position 2.
     - **BOTH_LEFT** or **SPLIT**: Not tested in this trajectory.

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to position-based rules for the identified case and color-specific logic.
