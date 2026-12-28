---
name: color-based-key-rearrangement-strategy
description: |
  **Color-Based Key Rearrangement Strategy**
---

## Purpose
A high-level framework for determining card rearrangement based on key color and card positions.

## When to Use
When a key press requires rearranging two cards of a specific color based on their positions in the queue.

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key pressed (K1, K2, or K3)
- Color mapping: K1=R, K2=B, K3=G
- Position analysis: BOTH_LEFT, BOTH_RIGHT, or SPLIT

## Workflow
1. **Identify Key Color**: Map the pressed key to its corresponding color (R/B/G).
2. **Locate Cards**: Determine the positions of the two cards of the key's color.
3. **Position Analysis**:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in each half
4. **Apply Rearrangement Rule**: Execute the color-specific rule for the identified position state.
5. **Execute Action**: Rearrange cards according to the derived rule, preserving the queue's six distinct cards.

## Verification
- Confirm that the rearrangement aligns with the color and position rules.
- Validate that the action results in a valid queue state (six distinct cards).

## Constraints / Guardrails
- The exact mechanics of rearrangement depend on the color and position state.
- This skill abstracts the lower-level rules but does not specify individual action details.
- The terminal reward is determined by the specific implementation of the rules.

## Output
A generalized framework for color-based key press logic, compatible with all lower-level skills.
