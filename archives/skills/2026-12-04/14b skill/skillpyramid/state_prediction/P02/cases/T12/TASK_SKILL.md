# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a specific cell in instance P02, applying glyph-specific conditional toggles based on the clicked cell's original value.

## Possible Strategies
Apply the shared glyph-state-conditional-toggle logic with instance-specific rules:
- Toggle the clicked cell (0↔1)
- For g3 with original value 1: toggle the cell to the right (if in bounds)
- Apply all changes simultaneously using the original board state
- Clip changes at board boundaries

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Core logic for value-dependent neighbor toggles
- **state-prediction-p02-h13**: Demonstrates g3 toggles with right neighbor effect when original value is 1
- **state-prediction-p02-h03**: Confirms g3 rules for original value 1 (toggle self and right neighbor)

## Execution Checklist
1. **Identify clicked cell**: Button G (row 3, column 1), glyph g3
2. **Check original value**: 1 (from input: "Board before click: 101001110", position G is 7th character: 1)
3. **Toggle clicked cell**: 1 → 0
4. **Apply g3 rule for original value 1**: Toggle cell to the right (H, column 2, row 3)
   - Original H value: 1 (8th character in "101001110")
   - New H value: 0
5. **Clip at boundaries**: No out-of-bounds toggles (H is valid cell)
6. **Apply changes simultaneously** using original board state:
   - A=1, B=0, C=1, D=0, E=0, F=1, G=0, H=0, I=0
7. **Final board state**: 101001000

## Cautions
- Assumes no chained clicks or intermediate rewards
- Does not handle unresolved cases (e.g., g3 on 0, g1 at bottom row)
- Requires explicit glyph transition rules not fully provided in context

Current observations and environment feedback always override this skill.