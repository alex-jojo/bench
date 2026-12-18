---
name: state-prediction-r07-h14
description: |
  Classifies the relationship between inspection pair stations after applying the core toggle operation.
---

# State Prediction R07 H14

## Purpose
Classifies the relationship (direct, indirect, disconnected) between inspection pair stations after applying the core toggle operation.

## When to Use
When analyzing the effect of a button press on the map state, specifically after toggling the track for an inspection pair.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current state of the map (track presence)

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).
2. [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggled track]
3. Classify the relationship based on the updated map state:
   - **Direct** if the track exists.
   - **Indirect** if stations are connected via other tracks (even if the direct track is absent).
   - **Disconnected** if no route exists between the stations.

## Verification
- Confirm the track between the inspection pair stations is toggled (present/absent).
- Validate the relationship classification matches the updated map state.

## Constraints / Guardrails
- Only modifies the track specified by the inspection pair.
- Does not handle indirect connections or other track modifications beyond the inspection pair.

## Output
The relationship classification (direct, indirect, disconnected) between the inspection pair stations after the toggle operation.
