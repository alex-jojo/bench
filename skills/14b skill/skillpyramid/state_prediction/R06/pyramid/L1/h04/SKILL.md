---
name: state-prediction-r06-h04
description: |
  Provisional Skill for Trajectory H04
---

# Provisional Skill for Trajectory H04

## Purpose
Predict track map changes based on button presses and station relationships for trajectory H04

## When to Use
When analyzing button press effects on a 5-station track map (A-E) with known relationship states

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, K3)
- Relationship status between inspection pair stations (direct, indirect, disconnected)

## Workflow
1. **K2 (CD) when C and D are indirectly connected** → *Remove AC*  
   (Step 1: C-D are indirectly connected via A; AC removed)
2. **K1 (AB) when A and B are indirectly connected** → *Add CD*  
   (Step 2: A-B are indirectly connected via D; CD added)
3. **K3 (BE) when B and E are disconnected** → [reuse skill: k3-be-relationship-edit | when: K3 pressed | provides: modify BE track based on B-E relationship state]

## Verification
- K2: AC removed from map after press
- K1: CD added to map after press
- K3: BE track modified or connected track removed based on B-E relationship state via [reuse skill: k3-be-relationship-edit]

## Constraints / Guardrails
- Only applies to specific button-relationship combinations
- Relationship status must be determined before button press
- Does not modify tracks unrelated to inspection pairs

## Output
- Updated track map with changes based on button press and relationship state
