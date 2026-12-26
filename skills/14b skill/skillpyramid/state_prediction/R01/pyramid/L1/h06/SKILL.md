---
name: state-prediction-r01-h06
description: |
  Provisional Skill for Instance H06 with Reuse Reference
---

# Provisional Skill for Instance H06

## Purpose
Execute button actions (K1, K2, K3) that modify tracks based on the inspection pair's pre-press relationship state (direct, indirect, disconnected), using a shared atomic pattern.

## When to Use
When processing button presses for instance H06, where track modifications depend on the connectivity state of the inspection pair.

## Inputs / Expected Context
- Current map state with all existing tracks
- Button pressed (K1, K2, K3)
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. For **K1 (AB)**:  
   - Use [reuse skill: track-toggle-based-on-relationship | when: K1 pressed | provides: modify AB track based on relationship state]  
2. For **K3 (BE)**:  
   - Use [reuse skill: track-toggle-based-on-relationship | when: K3 pressed | provides: modify BE track based on relationship state]  
3. For **K2 (CD)**:  
   - Use [reuse skill: track-toggle-based-on-relationship | when: K2 pressed | provides: modify CD track based on relationship state]  
   - Note: Historical evidence showed variable track additions (BC, AD) for indirect states, now standardized through delegation.

## Verification
- Direct relationships: Confirm the inspection pair's track is removed.  
- Disconnected relationships: Confirm the inspection pair's track is added.  
- Indirect relationships: Validate through the indirect-path-modification skill.

## Constraints / Guardrails
- Track modifications apply only to the inspection pair's direct connection.  
- Indirect relationship handling is delegated to the indirect-path-modification skill.  
- Preserves all other tracks unchanged.

## Output
A modified map state with the inspection pair's track either added (disconnected) or removed (direct), and indirect cases processed through delegated logic.
