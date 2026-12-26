---
name: state-prediction-q12-h06
description: |
  **Skill for Q12:** Execute key-specific card rearrangements using shared logic
---

# State Prediction Q12 H06

## Purpose
Apply key-specific card position rearrangements based on inspected color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) using a shared atomic operation.

## When to Use
When pressing K1 (B), K2 (G), or K3 (R) in the Q12 task, with the queue containing exactly two cards of the inspected color.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (B, G, R)
- Positions of the two cards of the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid color pair | provides: branch detection and rule application]
2. Observe the resulting queue state from the shared operation
3. Verify alignment with H06-specific examples:
   - K1 (B) SPLIT: Right blue card to front, left blue to position 4
   - K2 (G) BOTH_LEFT: First three positions replaced with positions 2,3,4; original first card to end
   - K3 (R) SPLIT: Right red card to end, intervening cards shifted up

## Verification
- Confirm the shared skill's branch detection matches the inspected color card positions
- Validate the rearrangement matches H06's observed patterns for tested cases

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist
- Unresolved: K2 (G) BOTH_RIGHT and K3 (R) BOTH_LEFT/R rules not tested in H06
- SPLIT behavior for K3 may vary based on red card positions

## Output
Queue state modified according to H06's key-specific rearrangement rules via the shared card-position-rearrangement logic
