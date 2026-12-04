---
name: state-prediction-tk04-h11
description: |
  Skill: Valve Behavior Based on Tank Comparisons (Delegates to Shared Logic)
---

# Valve Behavior Based on Tank Comparisons

## Purpose
Determine water level changes for valve actions by delegating tank comparisons to the shared logic, then applying valve-specific level modification rules.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to determine the resulting tank levels based on tank comparisons.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined level modification rules for each valve-comparison state pair

## Workflow
1. Identify the valve's connected tank pair:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Compare the left tank level to the right tank level using the shared logic:
   - [reuse skill: tank-comparison-based-valve-effect | when: valve opened and tank comparison state determined | provides: comparison state (HIGH/LOW/EQUAL)]
3. Apply valve-specific level changes based on the comparison state and predefined rules
4. Clamp any resulting negative levels to 0

## Verification
Confirm that the final levels match observed patterns for tested cases (e.g., V2 HIGH → A+1, B-1, C+1, D unchanged).

## Constraints / Guardrails
- Only the specified valve is active
- Negative tank levels are clamped to 0
- Unobserved comparison states (e.g., V1 EQUAL) require further validation
- Level modification rules must be explicitly defined for each valve-comparison state combination

## Output
Modified water levels [A', B', C', D'] after applying the valve's effect based on the comparison state
