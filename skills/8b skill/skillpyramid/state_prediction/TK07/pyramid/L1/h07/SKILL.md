---
name: state-prediction-tk07-h07
description: |
  Predicts tank levels after opening a valve by delegating to a shared atomic skill for standardized adjustments based on tank comparisons.
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**
Predicts tank levels after opening a valve by delegating to a shared atomic skill for standardized adjustments based on tank comparisons.

**When to Use**
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

**Inputs / Expected Context**
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

**Workflow**
1. **Receive inputs**: Capture current tank levels, valve, and comparison result.
2. **Apply adjustments**: Delegate to the shared skill to calculate level changes based on the comparison and valve:
   ```text
   [reuse skill: valve-adjustment-based-on-comparison | when: valve comparison | provides: standardized level adjustments]
   ```
3. **Clamp levels**: Set any negative tank level to zero.
4. **Return new levels**: Output the adjusted [A, B, C, D] after all changes.

**Verification**
- Confirm the comparison result matches the valve's connected tanks.
- Ensure all changes are applied simultaneously.
- Validate that no tank level is below zero.

**Constraints / Guardrails**
- Only the specified valve is active; others remain unchanged.
- Changes apply to all four tanks, even if not directly connected to the valve.
- Zero-clamping is mandatory for all tanks.
- Comparison results must be HIGH, EQUAL, or LOW.

**Output**
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes.
