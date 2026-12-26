---
name: state-prediction-r06-h02
description: |
  Provisional Skill for Button Actions
---

# Provisional Skill for Button Actions

## Purpose
Handle button press actions for K1, K2, and K3 based on the relationship state of their inspection pairs

## When to Use
When executing button presses (K1, K2, K3) in track map prediction tasks

## Inputs / Expected Context
- Current track map state
- Relationship status between inspection pair stations (direct, indirect, disconnected)
- Button pressed (K1, K2, or K3)

## Workflow
1. For K1 (AB) button:
   - If relationship is disconnected, add the AB track
   - If relationship is indirect, add a track that may be part of the goal (e.g., CD)
2. For K2 (CD) button:
   - If relationship is direct, add a track (e.g., BC) to complete the goal
3. For K3 (BE) button:
   [reuse skill: k3-be-relationship-edit | when: K3 pressed | provides: BE track edit based on relationship state]

## Verification
- K1: Track added matches expected pattern based on relationship state
- K2: Track added matches expected pattern based on relationship state
- K3: Track modification follows rules defined in k3-be-relationship-edit

## Constraints / Guardrails
- Only applies to K1, K2, and K3 button presses
- Relationship status must be determined before button press
- K3 action is delegated to k3-be-relationship-edit

## Output
- Modified track map with appropriate track additions or removals based on button press and relationship state
