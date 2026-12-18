# Valve Delta Calculation for V3 with EQUAL Comparison

## Purpose
Calculates the resulting water levels in [A, B, C, D] order after opening valve V3 with an EQUAL comparison between tanks C and D.

## Possible Strategies
1. **Valve Identification**: Confirm action is V3 (C-D comparison)
2. **Comparison Case**: Verify C and D levels are equal (9 = 9)
3. **Delta Application**: Use delta vector [0, 0, 0, +1] from valve-delta-rule-comparison-cases
4. **Simultaneous Update**: Apply delta to all tanks while clamping to ≥0

## Retrieved Lessons
- **Standardized Deltas**: Use [0, 0, 0, +1] for V3 EQUAL (from valve-delta-rule-comparison-cases)
- **Comparison Logic**: Confirm C=D before applying delta (from state-prediction-tk05-h02)
- **Delta Application**: Apply to all tanks simultaneously (from valve-rule-inference)

## Execution Checklist
- **Valve Check**: Confirmed action is V3 (C-D)
- **Comparison**: C=9, D=9 → EQUAL
- **Delta Vector**: [0, 0, 0, +1]
- **Calculations**:
  - A: 8 + 0 = 8
  - B: 8 + 0 = 8
  - C: 9 + 0 = 9
  - D: 9 + 1 = 10
- **Clamping**: All values ≥0

## Cautions
- Ensure correct delta vector for V3 EQUAL
- Verify comparison case before applying delta
- Apply all updates simultaneously to maintain consistency

Current observations and environment feedback always override this skill.