# Predict Board State After Clicking g1 (E) with Value 1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for instance P08 when clicking a g1 cell with value 1

## Possible Strategies
Apply glyph-specific transition rules for g1 using original board state, checking neighbor_table entries based on clicked value (1) and original neighbor values

## Retrieved Lessons
- state-prediction-p08-h12: Provides g1 transition rules with neighbor effects (flip self and down-left neighbor when cell is 1)
- state-prediction-p08-h01: Contains board state mapping and glyph-click correlation
- state-prediction-p08-h14: Confirms self-flip behavior for g1 regardless of value, but h12 provides more complete rules

## Execution Checklist
1. **Identify clicked cell**: E (row 2, column 2) with value 1
2. **Apply g1 rule for value 1**: 
   - Flip self (E) and down-left neighbor (G)
   - Down-left neighbor of E (2,2) is G (3,1)
3. **Check boundaries**: G (3,1) is within bounds
4. **Use original board state**: 
   - Original values: E=1, G=1
5. **Compute new values**:
   - E: 1 → 0
   - G: 1 → 0
6. **Leave all other cells unchanged**

## Cautions
- Assumes rule table from h12 is authoritative (overrides conflicting rules in other skills)
- Does not trigger chained clicks
- Applies changes simultaneously using original board state
- Boundary clipping: Only valid neighbors are affected

Current observations and environment feedback always override this skill.