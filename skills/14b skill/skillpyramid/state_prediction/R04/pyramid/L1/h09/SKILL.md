---
name: state-prediction-r04-h09
description: |
  Skill for Trajectory H09 with track toggle delegation
---

# Skill for Trajectory H09

## Purpose
Execute button press actions while delegating track toggling to a shared inspection pair mechanism

## When to Use
For trajectory H09 button press scenarios involving K1, K2, or K3, primarily when toggling tracks between AB, CD, or BE pairs

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Inspection pair relationship classification (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track]
2. For K3 (BE) presses:
   - In Step 1: Direct connection (BE present) → removed (observed in `["AD","AE","BD","BE"]` → `["AD","AE","BD"]`)
   - In Step 5: Disconnected state → should add BE but observed adding DE instead (conflict)
3. For K2 (CD) presses:
   - In Step 3: CD not present before press → removed (contradicts expected behavior)
4. For K1 (AB) presses: 
   - Not directly observed but inferred from pattern

## Verification
Confirm track changes match expected toggle behavior, noting discrepancies in Step 2 and Step 5

## Constraints / Guardrails
- Delegates core toggle logic but retains trajectory-specific exceptions
- Does not handle secondary track modifications (e.g., adding CE/DE)
- Conflicts remain in Step 2 (adds AC) and Step 5 (adds DE instead of BE)

## Output
Track modifications as per inspection pair toggle rules, with noted exceptions in H09 trajectory
