---
name: state-prediction-q09-h03
description: |
  Skill for Instance Q09 with K3 split rearrangement reuse
---

# K3 Green Split Rearrangement Integration

## Purpose
Apply color-specific queue rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) based on card distribution patterns, with specialized delegation for K3's split configuration.

## When to Use
Triggered when:
- Inspection color is Red (K1), Blue (K2), or Green (K3)
- Cards of the inspected color are in BOTH_LEFT, BOTH_RIGHT, or SPLIT configuration

## Inputs / Expected Context
- Queue with six distinct cards (two of each color: R, B, G)
- Inspection color assigned to K1, K2, or K3
- Card distribution pattern (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
### K1 (Red) Rules
- **BOTH_RIGHT**: Apply transformation `[original[2], original[3], original[4], original[5], original[6], original[1]]`

### K2 (Blue) Rules
- **BOTH_RIGHT**: Rotate left half right by one, keep right half unchanged

### K3 (Green) Rules
- **BOTH_LEFT**: Apply transformation `[original[5], original[1], original[2], original[3], original[4], original[6]]`
- **SPLIT**: [reuse skill: k3-green-split-rearrangement | when: SPLIT branch | provides: green card positioning]

## Verification
Confirm:
- For K1/BOTH_RIGHT: Position 6 card matches original position 1
- For K2/BOTH_RIGHT: Left half rotated right by one
- For K3/BOTH_LEFT: Position 5 card matches original position 1
- For K3/SPLIT: Left green card in position 4 and right green card in position 6

## Constraints / Guardrails
- Only apply rules for tested branches (BOTH_LEFT, BOTH_RIGHT)
- K3/SPLIT handling requires exact two green cards in queue
- Do not assume rules for untested configurations (e.g., K1/SPLIT)

## Output
Queue state transformed according to the applied rule for the inspected color and branch
