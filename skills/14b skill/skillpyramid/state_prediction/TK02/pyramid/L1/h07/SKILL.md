---
name: state-prediction-tk02-h07
description: |
  Skill: Valve Action Effects from Trajectory H07 with Delta Application Reuse
---

### Skill: Valve Action Effects from Trajectory H07

**Established Rules:**

- **V1 (A-B pair):**
  - **EQUAL (A = B):** Apply delta `[+1, 0, 0, -1]` (A↑, D↓).
  - **HIGH (A > B):** Apply delta `[-1, 0, -1, +1]` (A↓, C↓, D↑).

- **V2 (B-C pair):**
  - **HIGH (B > C):** Apply delta `[-1, 0, 0, 0]` (A↓).

- **V3 (C-D pair):**
  - **LOW (C < D):** Apply delta `[-1, 0, -1, 0]` (A↓, C↓).

**Unresolved Cases:**
- V1's **LOW (A < B)** case is untested.
- V2's **EQUAL (B = C)** or **LOW (B < C)** cases are untested.
- V3's **EQUAL (C = D)** or **HIGH (C > D)** cases are untested.

## Purpose
Provide valve-specific delta vectors for tested comparison cases, delegating the core delta application logic to a shared skill.

## When to Use
When executing a valve action (V1/V2/V3) with known comparison states between connected tanks, using predefined delta vectors from trajectory H07.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Comparison case (HIGH/EQUAL/LOW) derived from connected tanks

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: applying known delta vectors | provides: tank level updates]
   - For V1 EQUAL: Use delta `[+1, 0, 0, -1]`
   - For V1 HIGH: Use delta `[-1, 0, -1, +1]`
   - For V2 HIGH: Use delta `[-1, 0, 0, 0]`
   - For V3 LOW: Use delta `[-1, 0, -1, 0]`

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Validate the delta vector matches established rules for tested cases
- Ensure negative levels are clamped to zero (via shared skill)

## Constraints / Guardrails
- Only one valve can be active at a time
- Unresolved cases may produce unexpected results
- Delta vectors for untested cases are not defined in this skill

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives
