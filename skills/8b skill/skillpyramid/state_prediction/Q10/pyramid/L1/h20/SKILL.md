---
name: state-prediction-q10-h20
description: |
  Skill: Trigger position case detection and rearrangement for K1, K2, K3
---

## Skill: Trigger Position Case Detection and Rearrangement

## Purpose
Activates the position case detection and key-specific rearrangement logic for K1 (G), K2 (B), or K3 (R) based on the current queue state.

## When to Use
- When pressing K1 (G), K2 (B), or K3 (R) to determine the effect on the queue
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) to determine the color and rearrangement rules

## Workflow
1. **Identify Key and Color**: Determine the target color based on the pressed key (G for K1, B for K2, R for K3).
2. **Detect Position Case**: Use the position case detection logic to identify if the color cards are in BOTH_LEFT, SPLIT, or BOTH_RIGHT configuration.
3. **Delegate to Shared Skill**: Trigger the shared position case detection and rearrangement skill to apply the key-specific rule for the detected case.
4. **Update Queue**: The shared skill returns the updated queue after applying the rearrangement.

## Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case

[reuse skill: position-case-detection-and-rearrangement | when: key press detected | provides: position case detection and key-specific rearrangement]
