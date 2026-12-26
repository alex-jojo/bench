---
name: state-prediction-r04-h15
description: |
  Provisional Skill for Instance with Track Toggle Delegation
---

# Provisional Skill for Instance

## Purpose
Press buttons K1 (AB), K2 (CD), or K3 (BE) to toggle tracks between their assigned pairs based on pre-press relationships, with specific focus on observed inconsistencies in K1 and K3 behavior.

## When to Use
When executing button presses for K1, K2, or K3, particularly when the inspection pair relationship classification (direct/indirect/disconnected) needs to be evaluated before modifying tracks.

## Inputs / Expected Context
- Current track map state
- Button press (K1, K2, or K3)
- Relationship classification of the assigned inspection pair (AB, CD, or BE)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press occurs | provides: toggle track between inspection pair based on relationship]

## Verification
- Confirm track between inspection pair is toggled (present if absent, absent if present)
- Note discrepancies in observed trajectories where unrelated tracks are modified (e.g., K1 removing AD, K3 adding DE/AC)

## Constraints / Guardrails
- Unresolved cases: K1 may remove unrelated tracks (AD) when pressed; K3 may add unrelated tracks (DE/AC) when pressed
- Data inconsistencies observed in specific trajectories require further validation
- Assumes inspection pair relationship classification is accurate

## Output
Track between inspection pair is toggled based on pre-press relationship, with noted exceptions in specific trajectories
