---
name: state-prediction-tk04-h16
description: |
  Skill: Valve Action Patterns Based on Tank Comparisons
---

# Valve Action Patterns Based on Tank Comparisons

## Purpose
Apply observed valve action patterns for HIGH comparison states using a reusable tank comparison system.

## When to Use
When V1, V2, or V3 is opened and their connected tanks show a HIGH comparison (left > right).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
[reuse skill: tank-comparison-based-valve-effect | when: valve opened and comparison state detected | provides: comparison state (HIGH/LOW/EQUAL)]

## Verification
Confirm that the shared skill's HIGH-state patterns match the observed behavior in H16 steps 1-4.

## Constraints / Guardrails
- Only applies to HIGH comparison states (left > right)
- Other states (EQUAL/LOW) are untested in this trajectory
- Relies on shared skill's predefined change patterns
- Does not handle edge cases outside observed HIGH scenarios

## Output
Modified water levels [A', B', C', D'] after applying HIGH-state valve effects
