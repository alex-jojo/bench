---
name: state-prediction-q09-h04
description: |
  Skill for Instance Q09 with K3 Green Split Reuse
---

# Skill for Instance Q09

## Purpose
Execute color-specific rearrangement rules for K2 and K3, with K3's SPLIT case delegated to an atomic subskill.

## When to Use
Triggered by pressing K1, K2, or K3 when their inspection colors are present in specific configurations.

## Inputs / Expected Context
- Queue with six distinct cards (R, B, G colors, each appearing twice)
- Inspection color context for K1 (R), K2 (B), K3 (G)
- Card positions 1–6 (front to back)

## Workflow
1. For K3 (Green) presses:
   - If both green cards are split (one in 1–3, one in 4–6):
     [reuse skill: k3-green-split-rearrangement | when: split green cards | provides: move left green to position 4 and right green to position 6]
   - If both green cards are in positions 1–3 (BOTH_LEFT): Move them to positions 3 and 4.
   - If both green cards are in positions 4–6 (BOTH_RIGHT): Move them to positions 2 and 4.
2. For K2 (Blue) presses:
   - If both blue cards are in positions 1–3 (BOTH_LEFT): Move the second blue card to position 6.
   - If one blue card is in 1–3 and the other in 4–6 (SPLIT): Move the left blue card to position 5.
   - If both blue cards are in positions 4–6 (BOTH_RIGHT): [No established rule; avoid action]

## Verification
Confirm:
- For K3 SPLIT: Left green card in position 4, right green card in position 6 (via subskill output)
- For K3 BOTH_LEFT: Green cards in positions 3 and 4
- For K3 BOTH_RIGHT: Green cards in positions 2 and 4
- For K2 BOTH_LEFT: Second blue card in position 6
- For K2 SPLIT: Left blue card in position 5

## Constraints / Guardrails
- Only apply K3 rules when exactly two green cards exist
- Only apply K2 rules when exactly two blue cards exist
- Avoid K2 actions for BOTH_RIGHT until a verified rule is established
- Subskill reuse for K3 SPLIT must not alter non-green card positions

## Output
Queue state after executing the applicable color-specific rearrangement rule
