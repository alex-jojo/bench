# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

## Possible Strategies
1. Verify comparison status between connected tanks (A-B for V1, B-C for V2, C-D for V3)
2. Apply valve-specific level adjustments for the comparison case
3. Enforce non-negative levels and simultaneous changes

## Retrieved Lessons
- **valve-comparison-effects**: For V3 (C&D), LOW (C<D) causes C-1 and D+1. EQUAL (C=D) causes no change. HIGH (C>D) causes C+1 and D-1. Clamping to zero is required for negative values.

## Execution Checklist
- Confirm valve action (V3) and comparison result (LOW)
- Identify connected tanks (C&D)
- Apply C-1 and D+1 adjustments
- Verify levels remain non-negative
- Output updated levels [A, B, C, D]

## Cautions
- Only one valve opens per action
- Tank levels are nonnegative integers
- Unresolved cases (e.g., EQUAL for V2, HIGH for V3) are not tested in all scenarios

Current observations and environment feedback always override this skill.