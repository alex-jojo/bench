# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. **Verify valve-tank assignment**: Confirm V2 connects tanks B and C.
2. **Confirm comparison state**: Check B=9 vs C=1 → HIGH (left > right).
3. **Apply V2's HIGH adjustment rules**: 
   - B decreases by 1 (9 → 8)
   - C increases by 1 (1 → 2)
4. **Enforce zero-bound constraints**: All tanks remain ≥ 0.
5. **Preserve unaffected tanks**: A and D stay at 7 and 8.

## Retrieved Lessons
- **valve-comparison-effects**: Uses deterministic rules for HIGH/EQUAL/LOW comparisons with simultaneous adjustments and zero-bound clamping.

## Execution Checklist
- **Input Validation**: Ensure [A,B,C,D] = [7,9,1,8] and action = "V2".
- **Comparison Calculation**: B (9) > C (1) → HIGH.
- **Adjustment Application**:
  - B: 9 - 1 = 8
  - C: 1 + 1 = 2
- **Zero-Bound Check**: All values ≥ 0.
- **Final Output**: [A,B,C,D] = [7,8,2,8].

## Cautions
- Only apply V2's adjustments to B and C; A and D remain unchanged.
- Ensure all changes occur simultaneously.
- No negative levels allowed; clamped to 0 if needed.

Current observations and environment feedback always override this skill.