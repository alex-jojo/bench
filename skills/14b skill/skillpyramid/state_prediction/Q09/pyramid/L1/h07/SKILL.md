---
name: state-prediction-q09-h07
description: |
  Provisional Skill for Instance Q09 with atomic swap delegation
---

# Provisional Skill for Instance Q09

## Purpose
Execute color-specific card repositioning in the queue using a reusable atomic operation for split configurations

## When to Use
Triggered when:
- K1 (R) is pressed and red cards are in SPLIT configuration
- K2 (B) is pressed and blue cards are in SPLIT configuration
- K3 (G) is pressed and green cards are in SPLIT configuration (with unresolved behavior)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (R/B/G) to keys K1/K2/K3
- Precise positions of the two cards matching the inspection color

## Workflow
1. When K1 (R) is pressed:
   - Check if red cards are in SPLIT configuration (one in positions 1-3, one in 4-6)
   - If true, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: cross-half repositioning]
2. When K2 (B) is pressed:
   - Check if blue cards are in SPLIT configuration
   - If true, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: cross-half repositioning]
3. When K3 (G) is pressed:
   - Check if green cards are in SPLIT configuration
   - If true, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: cross-half repositioning] (behavior remains inconsistent)

## Verification
Confirm queue state changes match expected patterns:
- K1/SPLIT: Positions 1 ↔ 2 and 3 ↔ 4 swaps
- K2/SPLIT: Positions 1 ↔ 5 swaps
- K3/SPLIT: Unresolved behavior (inconsistent results)

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- K3/SPLIT outcomes are inconsistent and require validation
- Assumes queue maintains six distinct cards throughout

## Output
Modified queue state with repositioned cards based on:
- K1/SPLIT: Cross-half swaps between positions 1-2 and 3-4
- K2/SPLIT: Cross-half swaps between positions 1-5
- K3/SPLIT: Unresolved behavior (inconsistent results)
