# Predict Board State After Clicking g3 Button E

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state prediction for instance P03 when clicking a g3 cell with value 1

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using the original board state, considering the clicked cell's value

## Retrieved Lessons
- **state-prediction-p03-h08**: Confirms that clicking g3 on 1 flips only the clicked cell (no neighbor effects)
- **state-prediction-p03-h15**: Confirms that clicking g3 on 1 flips only the clicked cell
- **state-prediction-p03-h03**: Confirms that clicking g3 toggles its own value regardless of original state

## Execution Checklist
1. **Identify the clicked cell**: Button E (row 2, column 2) with glyph g3
2. **Check pre-click value**: 1 (from board state "110111100")
3. **Apply g3 rule for value 1**: Flip only the clicked cell (E) from 1 → 0
4. **Update board state**: 
   - Original: A=1, B=1, C=0, D=1, E=1, F=1, G=1, H=0, I=0
   - New: A=1, B=1, C=0, D=1, E=0, F=1, G=1, H=0, I=0
5. **Clip at boundaries**: No changes to out-of-bounds cells
6. **Final board state**: "110101100"

## Cautions
- g3's behavior for value 1 is confirmed by multiple trajectories
- No neighbor effects for g3 clicks (contrary to some earlier observations)
- Always use original board values for simultaneous updates

Current observations and environment feedback always override this skill.