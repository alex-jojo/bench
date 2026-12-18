---
name: state-prediction-q10-h04
description: |
  Skill: Delegates position case detection and rearrangement to shared logic for K1, K2, K3
---

# Skill: Applies Position Case Detection and Rearrangement via Shared Logic

## Purpose
Delegates position case detection (BOTH_LEFT/SPLIT/BOTH_RIGHT) and key-specific rearrangement to a shared skill, focusing on task-specific rule application for K1 (G), K2 (B), and K3 (R).

## When to Use
- When executing actions for K1, K2, or K3 in instance Q10
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)
- Predefined rules for each key-color combination

## Workflow
1. **Delegate to Shared Logic**: [reuse skill: position-case-detection-and-rearrangement | when: position case detection | provides: case-specific rearrangement] to identify the relative positions of the target color's cards and apply the corresponding transformation.
2. **Update Queue**: Reorder the queue according to the shared skill's output

## Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
