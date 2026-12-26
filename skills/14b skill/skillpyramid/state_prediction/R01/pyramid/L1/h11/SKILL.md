---
name: state-prediction-r01-h11
description: |
  Skill: Button Effects Based on Inspection Pair Relationships (Revised)
---

# Button Effects Based on Inspection Pair Relationships (Revised)

## Purpose
Apply track modifications to the inspection pair based on their pre-press relationship state using a reusable toggle mechanism.

## When to Use
When executing button actions (K1, K2, K3) that require modifying tracks based on the inspection pair's connectivity state.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. **K3 (BE):**
   - Use [reuse skill: track-toggle-based-on-relationship | when: K3 pressed | provides: modify BE track based on relationship]
   - For indirect relationships: Delegate to [reuse skill: indirect-path-modification | when: indirect BE relationship | provides: modify indirect path]

2. **K2 (CD):**
   - Use [reuse skill: track-toggle-based-on-relationship | when: K2 pressed | provides: modify CD track based on relationship]
   - For indirect relationships: Delegate to [reuse skill: indirect-path-modification | when: indirect CD relationship | provides: modify indirect path]

3. **K1 (AB):**
   - Use [reuse skill: track-toggle-based-on-relationship | when: K1 pressed | provides: modify AB track based on relationship]
   - For indirect relationships: Delegate to [reuse skill: indirect-path-modification | when: indirect AB relationship | provides: modify indirect path]

## Verification
- Confirm the track between the inspection pair is added/removed per the toggle rules.
- For indirect relationships, validate that the indirect-path-modification skill correctly alters auxiliary tracks.

## Constraints / Guardrails
- Direct and disconnected relationship handling is strictly governed by the track-toggle-based-on-relationship skill.
- Indirect relationship modifications are explicitly delegated to the indirect-path-modification skill.
- No local implementation of track addition/removal logic is retained in this skill.

## Output
A modified map state with the inspection pair's track toggled (added/removed) or indirect path modified, with all other tracks preserved.
