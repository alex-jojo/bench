---
name: state-prediction-q08-h17
description: |
  Provisional Skill for Instance Q08 with reused inspection logic
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific rules for key presses (K1, K2, K3) based on the spatial configuration of their assigned color cards, leveraging a shared inspection mechanism.

## When to Use
Use when executing key presses (K1, K2, K3) in the context of the Q08 instance, where the assigned color cards' positions determine the action.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Predefined rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: key press and color assignment | provides: configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. Apply the following instance-specific rules based on the configuration from step 1:
   - **K1 (G):** 
     - **BOTH_RIGHT:** Move the first G to the front and shift the left half (positions 1–3) right by one.
     - *Example:* `[B85, R26, R34, B83, G13, G8]` → `[G13, B85, R26, R34, B83, G8]`.
   - **K3 (B):** 
     - **BOTH_RIGHT:** Rotate the left half (positions 1–3) right by one.
     - *Example:* `[G13, R26, R34, B83, G8, B85]` → `[R34, G13, R26, B83, G8, B85]`.
   - **K2 (R):** 
     - **BOTH_LEFT:** Swap position 1 (left half) with position 4 (right half).
     - *Example:* `[R26, R34, B83, B85, G13, G8]` → `[B85, R26, R34, B83, G13, G8]`.

## Verification
- Confirm the shared inspection skill correctly identified the color pair and configuration.
- Validate the instance-specific rule was applied as specified for the key and configuration.
- Ensure untested configurations (e.g., SPLIT) are explicitly avoided unless validated.

## Constraints / Guardrails
- Specific rules for each key and configuration are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) must be explicitly noted and avoided unless validated.

## Output
- A determined action (swap/move rule) based on the key and configuration of the assigned color cards, as defined for the Q08 instance.
