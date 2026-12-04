---
name: state-prediction-r05-h04
description: |
  Provisional Skill for Button Actions with Track Toggle Delegation
---

# Provisional Skill for Button Actions with Track Toggle Delegation

## Purpose
Handle button presses by toggling tracks between inspection pairs (AB/CD/BE) based on relationship state (direct/indirect/disconnected) through a shared atomic capability.

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE)
2. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]
3. Verify the updated track map reflects the toggle (removed if direct, added if indirect/disconnected)

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Constraints / Guardrails
- Relies on `toggle-inspection-pair-track` for core logic
- Does not handle edge cases where button presses affect unrelated tracks (e.g., K1 Step 1)
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)

## Output
- Updated track map with the inspection pair's track toggled based on relationship state, as delegated by `toggle-inspection-pair-track`
