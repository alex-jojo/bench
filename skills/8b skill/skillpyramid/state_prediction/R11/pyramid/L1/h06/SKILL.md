---
name: state-prediction-r11-h06
description: |
  Applies button action rules using pre-press relationship classification from track-relationship-classifier
---

## Purpose
Applies button action rules to predict track state changes based on pre-press relationship classification.

## When to Use
- When determining track edits for button presses in a 5-station map.
- After classifying inspection pairs as direct/indirect/disconnected.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-press state evaluation | provides: direct/indirect/disconnected classification] to determine the inspection pair's relationship.
2. **Apply Button Rule**: 
   - For K1 (AB): Toggle AB track presence.
   - For K2 (CD): Toggle CD track presence.
   - For K3 (BE): Toggle BE track presence.
3. **Update Map State**: Reflect the track change in the map configuration.

## Verification
- Confirm track edits match the button's toggle rule.
- Validate relationship classification influences the edit decision.

## Constraints / Guardrails
- Only evaluates current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- Updated track configuration after applying the button's toggle rule.
