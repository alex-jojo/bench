---
name: state-prediction-tk07-h12
description: |
  Predicts tank level changes by reusing standardized valve adjustment logic for comparison-based scenarios
---

## Skill: Valve Effects Based on Tank Comparisons with Reuse

### Purpose
Predicts tank level changes by reusing standardized valve adjustment logic for comparison-based scenarios. This skill acts as a wrapper that delegates concrete adjustments to the shared `valve-adjustment-based-on-comparison` skill.

### When to Use
- When predicting tank level changes after opening a valve (V1, V2, or V3) with known comparison results (HIGH, EQUAL, LOW) between its connected tanks.

### Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

### Workflow
1. **Determine comparison**: Identify the comparison (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.
2. **Delegate adjustment**: Call the shared skill `valve-adjustment-based-on-comparison` with the valve and comparison result as parameters.
3. **Return result**: Output the adjusted [A, B, C, D] from the shared skill's calculation.

[reuse skill: valve-adjustment-based-on-comparison | when: valve opened and comparison known | provides: comparison-driven adjustments]

### Verification
- Confirm the comparison result matches the valve's connected tanks.
- Validate that the shared skill's output adheres to zero-clamping constraints.

### Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Must provide valid comparison results (HIGH, EQUAL, LOW).
- Cannot modify the shared skill's adjustment logic directly.

### Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes.
