---
name: state-prediction-tk09-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Established Rules:**
- **V1 (A-B comparison):**
  - **LOW (A < B):** B-1, C-1
  - **EQUAL (A = B):** C-1
- **V2 (B-C comparison):**
  - **LOW (B < C):** D+1
- **V3 (C-D comparison):**
  - **LOW (C < D):** A-1, D+1

## Purpose
Define specific valve action rules observed in trajectory H19 for water level prediction.

## When to Use
When applying valve effects based on observed patterns from trajectory H19.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH)

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank comparison and effect application]

## Verification
- Confirm valve action matches observed rules from trajectory H19
- Validate tank level changes match predefined deltas
- Ensure no negative tank levels after clamping

## Constraints / Guardrails
- Only applies to valve actions observed in trajectory H19
- Assumes predefined rules are accurate for the given trajectory
- Effect rules are explicitly defined for each valve and comparison state

## Output
Updated water levels [A, B, C, D] after applying trajectory H19's valve rules
