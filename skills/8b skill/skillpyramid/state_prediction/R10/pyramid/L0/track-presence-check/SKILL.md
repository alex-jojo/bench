---
name: track-presence-check
description: |
  Determines the relationship (direct, disconnected) between inspection pair stations based on the presence of their direct track in the initial map state.
---

# Track Presence Check

## Purpose
Classifies the relationship between two stations based on the presence of their direct track in the initial map state.

## When to Use
When evaluating the pre-press relationship for an inspection pair (AB, CD, BE) in the initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (e.g., AB, CD, BE)

## Workflow
1. Check if the direct track between the inspection pair's stations exists in the initial map state.
2. If the track exists → **Direct** relationship.
3. If the track does not exist → **Disconnected** relationship.
4. **Indirect** relationships are not applicable here, as the initial state lacks connecting tracks for AB, CD, or BE.
5. [reuse skill: track-presence-check | when: initial state evaluation | provides: direct/disconnected classification]

## Verification
- Confirm the initial map state tracks: ["AD", "AE", "BC", "DE"] do not include AB, CD, or BE.
- Validate that the classification matches the expected "disconnected" state for all inspection pairs.

## Constraints / Guardrails
- Only applies to the initial map state.
- Does not account for indirect connections or dynamic changes during button presses.
- Assumes the inspection pair's track is explicitly checked for presence.

## Output
- "disconnected" if the inspection pair's track is absent in the initial state.
- "direct" if the inspection pair's track is present in the initial state.
