---
name: state-prediction-tk07-h06
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons with Reuse
---

### Skill: Valve Effect Rules Based on Tank Comparisons

#### Purpose
Applies tank level adjustments based on pairwise comparisons between connected valves (V1-V3) using the canonical valve adjustment rules. Retains specific examples and unresolved cases from original trajectory data.

#### When to Use
- When analyzing tank level changes for specific valve-comparison combinations in trajectory H06
- For comparisons with resolved rules (HIGH/EQUAL/LOW) as documented in the trajectory

#### Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

#### Workflow
1. [reuse skill: valve-adjustment-based-on-comparison | when: comparison result known | provides: standardized adjustment rules]
2. Validate inputs match expected format and constraints.
3. Return adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes, with unresolved cases documented.

#### Unresolved Cases
- **V1 (A < B):** No evidence to determine how the valve affects tanks in this case.
- **V2 (B > C or B < C):** No examples to establish rules for these comparisons.
- **V3 (C > D or C = D):** No data to define effects for these scenarios.

#### Verification
- Confirm the comparison result matches the valve's connected tanks.
- Validate that adjustments follow the canonical rules from the referenced skill.
- Ensure negative levels are clamped to zero.

#### Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Changes apply to all four tanks, even if not directly connected to the valve.
- Zero-clamping is mandatory for all tanks.
- Comparison results must be HIGH, EQUAL, or LOW.

#### Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes, with unresolved cases documented.
