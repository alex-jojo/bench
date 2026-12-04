---
name: state-prediction-q09-h20
description: |
  Provisional Skill for Instance Q09 with atomic swap operation reuse
---

# Provisional Skill for Instance Q09

## Purpose
Apply tested card-swap rules for K1 (Red) and K2 (Blue) while delegating the core positional analysis to a reusable operation

## When to Use
Triggered when:
- K1 (Red) is pressed with split red cards (one in 1-3, one in 4-6)
- K2 (Blue) is pressed with both blue cards in right half (positions 4-6)
- K3 (Green) is pressed (behavior remains untested)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (R/B/G to K1/K2/K3)
- Trajectory H20 context with specific card positions

## Workflow
1. For K1 (Red): 
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: split red cards | provides: position analysis]
   - Execute position 1 ↔ 4 swap (per H20 steps 3-4)
2. For K2 (Blue):
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: both blue cards in right half | provides: position analysis]
   - Execute positions 1 ↔ 2 swap (per H20 steps 1-2)
3. For K3 (Green): 
   - No defined behavior (untested in H20)
   - Do not assume any specific swap pattern

## Verification
Confirm:
- For K1: Positions 1 and 4 contain swapped red cards
- For K2: Positions 1 and 2 contain swapped blue cards
- For K3: No verification possible due to untested behavior

## Constraints / Guardrails
- Only applies to tested conditions (K1 split, K2 right-half)
- Does not assume K3 behavior without explicit evidence
- Depends on queue maintaining six distinct cards
- Reuse reference handles position analysis but not specific swap patterns

## Output
Queue state modified according to tested K1/K2 rules, with K3 behavior remaining undefined
