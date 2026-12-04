---
name: state-prediction-q07-h01
description: |
  Provisional Skill for Instance Q07
---

# Provisional Skill for Instance Q07

## Purpose
Execute key-specific rearrangement rules for observed queue states, delegating positional analysis to a shared atomic skill.

## When to Use
When executing key press actions (K1, K2, K3) in instance Q07 where the inspected color's cards exhibit known spatial configurations (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapped to the chosen key (K1: B, K2: R, K3: G)
- Predefined key-specific transformation rules for valid spatial cases

## Workflow
1. [reuse skill: color-positional-rearrangement | when: inspection color cards are in a valid spatial configuration | provides: spatial case detection (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. Apply key-specific transformation based on detected case:
   - **K2 (Red):**
     - If both red cards are in positions 1–3: Swap positions 1 ↔ 5
     - If both red cards are in positions 4–6: Swap positions 5 ↔ 6
   - **K3 (Green):**
     - If green cards are split: Swap positions 3 ↔ 6
     - If both green cards are in positions 4–6: No change to queue

## Verification
- Confirm spatial case detection matches actual card positions
- Validate key-specific transformation was applied as defined

## Constraints / Guardrails
- Only applicable to instance Q07 with verified transformation rules
- K1 behavior remains unresolved due to inconsistent evidence

## Output
Queue state modified according to key-specific transformation rules, with spatial analysis delegated to shared atomic skill
