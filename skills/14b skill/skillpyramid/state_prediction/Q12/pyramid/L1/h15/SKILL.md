---
name: state-prediction-q12-h15
description: |
  Skill for Instance Q12 using shared card-position-rearrangement logic
---

# Instance Q12 with Card Position Rearrangement

## Purpose
Execute key presses (K1, K2, K3) that rearrange cards based on the inspected color's distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) using the shared card-position-rearrangement mechanism.

## When to Use
When executing key presses in trajectory H15 where the queue contains exactly two cards of the inspected color (B, G, R) for the pressed key.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (K1: B, K2: G, K3: R)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid color pair | provides: branch-type determination and rearrangement]
2. Observe the resulting queue state from the rearrangement operation
3. Confirm the transformation aligns with the documented patterns for H15 trajectory where applicable

## Verification
- Validate that the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) was correctly identified by the shared skill
- Confirm the rearrangement follows the key-specific rules defined in the shared skill's documentation
- Note that unresolved cases (e.g., K1-SPLIT) remain untested but follow the shared mechanism

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue
- Unobserved branch-type combinations (e.g., K1-SPLIT) may produce undefined results
- The shared skill's constraints about color-count validation apply

## Output
A transformed queue state resulting from the key press, following the specific rules documented in H15 trajectory where applicable
