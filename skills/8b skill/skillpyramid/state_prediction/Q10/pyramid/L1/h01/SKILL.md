---
name: state-prediction-q10-h01
description: |
  Skill: Apply position case detection and key-specific rearrangement rules for K1 (G), K2 (B), and K3 (R) by reusing shared logic
---

# Skill: Apply Position Case Detection and Rearrangement

## Purpose
Execute key-specific rearrangement rules for K1 (G), K2 (B), and K3 (R) by reusing shared position case detection and transformation logic.

## When to Use
- When applying K1, K2, or K3 presses to the queue
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) to press
- Predefined rules for each key-color combination

## Workflow
1. **Detect and Transform**: [reuse skill: position-case-detection-and-rearrangement | when: position case detection | provides: case classification and transformation] to automatically detect the card position case (BOTH_LEFT/SPLIT/BOTH_RIGHT) and apply the corresponding key-specific rearrangement rule for the target key (K1/G, K2/B, or K3/R). This handles all transformation logic through the shared skill.

## Verification
- Confirm the new queue matches expected transformations from recorded examples (e.g., H01 step 2 for K1 BOTH_RIGHT)
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT with different positions) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
