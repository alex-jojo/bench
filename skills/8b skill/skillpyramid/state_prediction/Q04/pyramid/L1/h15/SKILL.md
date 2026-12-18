---
name: state-prediction-q04-h15
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with Reuse of Atomic Operation
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

#### Purpose
Define rearrangement rules for keys K1 (Red), K2 (Green), and K3 (Blue) based on card positions and color splits, using a reusable atomic operation for moving right cards to left half positions.

#### When to Use
- When applying key presses to rearrange cards in the queue based on color splits (one card in each half).

#### Inputs / Expected Context
- The queue contains six distinct cards with two of each color (R, G, B).
- The target color (R, G, or B) is determined by the key (K1, K2, K3).
- The cards are split between left (positions 1–3) and right (positions 4–6) halves.

#### Workflow
1. **Identify Split Case**: Check if the target color has one card in each half (split case).
2. **Invoke Atomic Operation**: Use the reusable skill to move the right card of the target color to a predefined position in the left half:
   ```text
   [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case | provides: left-half relocation]
   ```
3. **Handle Non-Split Cases**: For both-left or both-right cases, apply key-specific rules (not covered by the atomic operation).

#### Verification
- Confirm the moved card is in the left half and the queue state matches the expected transformation.
- Validate that non-split cases follow key-specific rules without interference from the atomic operation.

#### Constraints / Guardrails
- Only applicable during split cases for the atomic operation.
- Key-specific rules for non-split cases must remain intact.
- The atomic operation assumes consistent target positions per key (K1: position 4, K2: position 3, K3: position 4).

#### Output
- The right card of the target color is relocated to a specific position in the left half, altering the queue state accordingly.
- Non-split cases retain their original key-specific behavior.
