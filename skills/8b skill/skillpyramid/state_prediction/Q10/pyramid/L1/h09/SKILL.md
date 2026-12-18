---
name: state-prediction-q10-h09
description: |
  Skill: Delegate position case detection and key-specific rearrangement to a shared atomic skill for consistent transformation logic
---

### Skill: Apply Position Case Detection and Rearrangement

## Purpose
Delegate position case detection (BOTH_LEFT/SPLIT/BOTH_RIGHT) and key-specific rearrangement to a shared atomic skill, then execute the resulting transformation.

## When to Use
- When pressing K1 (G), K2 (B), or K3 (R) to modify the queue
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target color for the key (G, B, or R)
- Predefined rules for each key-color combination

## Workflow
1. **Detect Position Case**: Use the shared skill to identify whether the target color's cards are BOTH_LEFT, SPLIT, or BOTH_RIGHT.
2. **Apply Rearrangement**: Delegate to the shared skill to determine the exact transformation based on the key and case.
3. **Update Queue**: Execute the transformation and return the new queue state.

## Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case

[reuse skill: position-case-detection-and-rearrangement | when: position case detection and key-specific rearrangement | provides: atomic position case analysis and transformation]
