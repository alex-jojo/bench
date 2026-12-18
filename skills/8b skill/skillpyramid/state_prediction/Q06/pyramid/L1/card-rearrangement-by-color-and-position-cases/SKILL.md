---
name: card-rearrangement-by-color-and-position-cases
description: |
  Abstract skill for rearranging cards based on color and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for keys K1 (G), K2 (B), and K3 (R)
---

## Purpose
Provides a unified framework for rearranging cards based on their color and position relative to the queue halves. This skill abstracts the common procedural logic of position-dependent swaps across all keys, while delegating specific rules to lower-level skills.

## When to Use
- When needing to apply color-position-based card swaps for keys K1 (G), K2 (B), or K3 (R)
- When the queue state requires determining card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT) for a specific color

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, B, or R) associated with a key (K1, K2, or K3)
- Available action budget (number of allowed presses)

## Workflow
1. **Identify Color Case**: Determine if the target color's cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half).
2. **Select Key Rule**: Use the appropriate lower-level skill for the key-color pair (e.g., [reuse skill: state-prediction-q06-h01 | when: K2 (B) | provides: blue-position-rules]).
3. **Apply Swap**: Execute the position-specific swap defined by the lower-level skill for the identified case.
4. **Verify State**: Confirm the queue state aligns with the expected transformation for the case.
5. **Repeat**: Continue until the goal state is achieved or the budget is exhausted.

## Verification
- Check if the card positions match the expected case (BOTH_LEFT, BOTH_RIGHT, SPLIT) after the swap.
- Confirm the queue state aligns with the target configuration or the observed rules in the trajectory.

## Constraints / Guardrails
- **Specific Rules**: Exact swap patterns are defined in lower-level skills (e.g., K1 SPLIT swaps 4↔6, K2 BOTH_RIGHT swaps 2↔6).
- **No Generalization**: This skill does not define swap logic directly; it delegates to precise rules in individual skills.
- **Case Sensitivity**: The same key-color pair may have different rules across trajectories (e.g., K2 SPLIT may swap 1↔6 or 3↔6 depending on context).

## Output
- Updated queue state after applying the position-based swap
- Status of goal achievement (reward 1) or budget exhaustion (reward 0)
