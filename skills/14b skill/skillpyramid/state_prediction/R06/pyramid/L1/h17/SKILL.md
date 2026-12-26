---
name: state-prediction-r06-h17
description: |
  Skill: Button Press Effects on Track Map
---

# Button Press Effects on Track Map

## Purpose
Predict track map changes based on button press and inspection pair relationship states

## When to Use
When analyzing button press effects on a track map with stations A-E and buttons K1-K3

## Inputs / Expected Context
- Current track map state
- Inspection pair relationship status (direct, indirect, disconnected)
- Button pressed (K1, K2, or K3)

## Workflow
1. For K1 (AB inspection pair):
   - If A/B are disconnected: Add AB track
   - If A/B are directly connected: Remove a track connected to A or B
   - If A/B are indirectly connected: Add a track connected to A or B

2. For K2 (CD inspection pair):
   - If C/D are disconnected: Add a track connected to D
   - If C/D are indirectly connected: Remove a track connected to C
   - If C/D are directly connected: Add a track connected to C

3. For K3 (BE inspection pair):
   [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

## Verification
- Track changes align with inspection pair relationship state
- Only tracks connected to inspection pair stations are modified
- Relationship state is evaluated before button press

## Constraints / Guardrails
- Only applies to buttons K1-K3 and their respective inspection pairs
- Relationship state must be determined before button press
- Edits are limited to tracks connected to inspection pair stations

## Output
- Updated track map with one track added or removed based on button press and inspection pair relationship state
