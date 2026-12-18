---
name: state-prediction-r10-h01
description: |
  Determines button press effects and relationship classification using track-presence-check for inspection pairs.
---

# Button Press Effects and Relationship Classification

## Purpose
Applies toggle rules for K1 (AB), K2 (CD), K3 (BE) buttons based on pre-press track presence, using track-presence-check for relationship classification.

## When to Use
When evaluating button press effects for inspection pairs AB, CD, BE with track toggle logic.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button press action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: evaluating pre-press relationship | provides: track presence validation]
2. If track exists → **Direct** relationship; if absent → **Disconnected** relationship.
3. Apply toggle rule for the button:
   - K1 (AB): Toggle AB track
   - K2 (CD): Toggle CD track
   - K3 (BE): Toggle BE track
4. For K3 (BE), note potential anomalies like step 1 in H01 (removing AD instead of toggling BE).

## Verification
- Confirm track presence check via track-presence-check skill
- Validate toggle rule application matches observed behavior
- Check for anomalies in edge cases (e.g., H01 step 1)

## Constraints / Guardrails
- Only applies to initial map state
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections or dynamic changes during presses

## Output
- Updated track state after button press
- Relationship classification (direct/disconnected) for inspection pair
