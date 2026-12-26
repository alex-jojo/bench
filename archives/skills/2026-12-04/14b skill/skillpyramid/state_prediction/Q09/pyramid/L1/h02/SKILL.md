---
name: state-prediction-q09-h02
description: |
  Provisional Skill for Instance Q09 with shared card-swap delegation
---

# Provisional Skill for Instance Q09

## Purpose
Execute card repositioning operations for specific inspection key configurations by delegating to a shared atomic swap mechanism.

## When to Use
Triggered when:
- K1 (R) detects BOTH_LEFT or SPLIT configurations
- K2 (B) detects SPLIT configuration
- K3 (G) detects SPLIT configuration

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (R/B/G) to keys K1/K2/K3
- Observed card positions for the inspection color

## Workflow
1. For K1 (R):
   - If both red cards are in positions 1–3, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_LEFT | provides: repositioning based on higher-level rules]
   - If red cards are split across halves, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: repositioning based on higher-level rules]
2. For K2 (B):
   - If blue cards are split across halves, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: repositioning based on higher-level rules]
3. For K3 (G):
   - If green cards are split across halves, trigger [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: repositioning based on higher-level rules]

## Verification
Confirm queue state modifications align with higher-level rule definitions for:
- K1 (R): BOTH_LEFT and SPLIT cases (verified in steps 1–2 and 6–7)
- K2 (B): SPLIT case (verified in step 6–7)
- K3 (G): SPLIT case (verified in step 6–7)

## Constraints / Guardrails
- Only applies to tested configurations (K1 BOTH_LEFT/SPLIT, K2 SPLIT, K3 SPLIT)
- Avoid assumptions for untested scenarios (K3 BOTH_LEFT/BOTH_RIGHT, K1 BOTH_RIGHT)
- Depends on accurate inspection color mapping and position tracking

## Output
Queue state modified according to higher-level rules for the triggered configuration
