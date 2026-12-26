---
name: state-prediction-tk07-h05
description: |
  Skill: Valve Effect Rules Based on Comparison with Reused Atomic Capability
---

## Skill: Valve Effect Rules Based on Comparison with Reused Atomic Capability

### Supported Rules
[reuse skill: valve-adjustment-based-on-comparison | when: valve comparison known | provides: tank level adjustments]

### Applicability
- This skill delegates to the canonical valve adjustment mechanism for all valve-comparison scenarios.
- Maintains original applicability conditions from the source skill.

### Unresolved Cases
- **V3's LOW comparison effect:** The third step's after state (C=1, D=4) contradicts expected changes (C=2, D=3). This could indicate a typo, alternative rules, or unobserved behavior. Further evidence is required to confirm V3's exact effect under LOW comparisons.

## Purpose
Applies conditional level changes to tanks based on valve comparison states by delegating to the standardized atomic adjustment mechanism.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Trigger adjustment**: Use the canonical valve adjustment mechanism to calculate new levels.
2. **Pass parameters**: Provide current levels, valve identifier, and comparison result to the shared skill.
3. **Receive output**: Get the adjusted [A, B, C, D] after applying simultaneous changes with zero-clamping.

## Verification
- Confirm the comparison result matches the valve's connected tanks.
- Ensure all changes are applied simultaneously through the shared skill.
- Validate that no tank level is below zero.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Changes apply to all four tanks, even if not directly connected to the valve.
- Zero-clamping is mandatory for all tanks.
- Comparison results must be HIGH, EQUAL, or LOW.

## Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes.
