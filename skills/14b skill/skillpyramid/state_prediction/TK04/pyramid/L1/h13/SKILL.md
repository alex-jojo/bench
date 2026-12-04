---
name: state-prediction-tk04-h13
description: |
  Skill: Valve Behavior from Observed Trajectory H13 with Reuse
---

# Valve Behavior from Observed Trajectory H13

## Purpose
Apply observed valve behavior patterns for V1 and V2 based on tank comparisons, delegating comparison logic to shared atomic skill

## When to Use
When executing V1 or V2 actions with known comparison states (LOW, EQUAL, HIGH) from trajectory H13

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1 or V2)

## Workflow
[reuse skill: tank-comparison-based-valve-effect | when: valve action | provides: comparison state]
1. For V1 (A-B):
   - When comparison result is LOW (A < B), expect B to increase by 1
   - When comparison result is EQUAL (A = B), no changes observed
   - When comparison result is HIGH (A > B), no changes observed
2. For V2 (B-C):
   - When comparison result is EQUAL (B = C), expect B and C to increase by 1
   - When comparison result is HIGH (B > C), expect A to increase by 1, B to decrease by 1, C to increase by 1
   - When comparison result is LOW (B < C), behavior is unresolved

## Verification
Confirm changes match observed patterns from trajectory H13 for V1 and V2 when comparison states are LOW, EQUAL, or HIGH

## Constraints / Guardrails
- Only applies to V1 and V2
- Does not assume behavior for untested comparison states (e.g., V2 with B < C)
- Respects negative level clamping to 0

## Output
Modified water levels [A', B', C', D'] based on valve action and observed comparison state patterns from trajectory H13
