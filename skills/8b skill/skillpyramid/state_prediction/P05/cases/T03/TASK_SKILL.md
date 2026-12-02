# g3 Cell Click Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions when clicking a g3 cell with value 1 in the P05 benchmark, following glyph-specific transition rules.

## Possible Strategies
1. Confirm clicked cell (I) has glyph g3 and value 1
2. Apply g3 transition rule for value 1: toggle itself
3. Preserve all other cells unchanged
4. Generate predicted board state using original values

## Retrieved Lessons
- **g3 Transition Rule**: When value is 1, toggle the clicked cell itself (confirmed by state-prediction-p05-h06 and state-prediction-p05-h07)
- **Boundary Handling**: Rightmost column cells (like I) only affect themselves (from state-prediction-p05-h12)
- **Simultaneous Updates**: All changes must use original board state (from state-prediction-p05-h17)

## Execution Checklist
1. **Verify Glyph**: Confirm cell I has glyph g3 (from tiles data)
2. **Check Value**: Confirm cell I value is 1 (from before: 001110111)
3. **Apply Rule**: 
   - Since value is 1, toggle cell I (1 → 0)
   - No changes to adjacent cells (right boundary)
4. **Preserve Others**: All other cells (A-H) remain unchanged
5. **Generate Output**: New state is 001110110

## Cautions
- No executable commands available, focus on logical prediction
- g3 rules differ from g2 toggle mechanics (no adjacent cell effects)
- Must use original board state (001110111) for all calculations
- Verify cell I is rightmost column (column 3) before applying boundary rules

Current observations and environment feedback always override this skill.