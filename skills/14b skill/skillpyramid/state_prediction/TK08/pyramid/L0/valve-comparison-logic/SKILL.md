---
name: valve-comparison-logic
description: |
  Determine comparison state (HIGH/LOW/EQUAL) for connected tanks before valve action
---

# Valve Comparison Logic

## Purpose
Evaluate the relative water levels of connected tanks (LEFT vs RIGHT) for a given valve to determine the comparison state that triggers specific action rules

## When to Use
Before opening any valve (V1, V2, or V3) to assess the current state of connected tanks

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: valve action preparation | provides: tank comparison state]
2. Identify the tank pair connected by the valve:
   - V1: A (LEFT) and B (RIGHT)
   - V2: B (LEFT) and C (RIGHT)
   - V3: C (LEFT) and D (RIGHT)
3. Compare LEFT and RIGHT values:
   - HIGH: LEFT > RIGHT
   - LOW: LEFT < RIGHT
   - EQUAL: LEFT == RIGHT
4. Return the comparison state for use in valve action rules

## Verification
Confirm that the comparison correctly identifies:
- HIGH when left tank level exceeds right
- LOW when left tank level is less than right
- EQUAL when levels match

## Constraints / Guardrails
- Only applies to the specific tank pairs assigned to each valve
- Does not modify tank levels, only evaluates their current state
- Must be used before any valve action is executed

## Output
Comparison state (HIGH, LOW, EQUAL) for the specified valve's connected tanks
