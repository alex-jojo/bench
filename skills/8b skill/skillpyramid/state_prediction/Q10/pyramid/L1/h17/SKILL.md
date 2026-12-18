---
name: state-prediction-q10-h17
description: |
  Skill: Applies key-specific rearrangement rules using shared position case detection
---

# Skill: Applies Key-Specific Rearrangement Rules

## Purpose
Executes key-specific transformations by reusing shared position case detection and rearrangement logic for K1 (G), K2 (B), and K3 (R).

## When to Use
- When executing actions for K1, K2, or K3 in the card queue task
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)

## Workflow
1. [reuse skill: position-case-detection-and-rearrangement | when: detecting position cases | provides: case-based rearrangement]
2. Use the detected position case and key-color mapping to apply deterministic transformations
3. Confirm the new queue matches expected transformations from recorded examples

## Verification
- Validate the updated queue against known transformation patterns
- Confirm the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Relies on consistent position case detection from the referenced skill
- Unresolved cases (e.g., K1 BOTH_LEFT, K3 SPLIT) require additional observations

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
