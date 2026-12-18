# Predict Board State for P01 Benchmark

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g2 and value 1 in the P01 benchmark, applying transition rules based on original board state and glyph-specific neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1)
2. Apply base toggle operation to the clicked cell
3. Determine neighbor stencil pattern for g2 based on original value
4. Calculate neighbor updates using original board state
5. Apply all changes simultaneously using original board state

## Retrieved Lessons
- **toggle-clicked-cell**: Base operation for flipping clicked cell value (0↔1)
- **state-prediction-p01-h14**: Glyph-specific neighbor rules for g2 (toggle right neighbor when original value is 1)
- **state-prediction-p01-h10**: Board transition rules for g2 with neighbor interactions

## Execution Checklist
1. **Identify clicked cell**: Button E (row 2, column 2) with glyph g2
2. **Check original value**: Confirm clicked cell value is 1 (from "011011011" before click)
3. **Apply base toggle**:
   - Toggle clicked cell (E) from 1 → 0
4. **Apply glyph-specific rules**:
   - Since original value was 1, toggle right neighbor (F)
   - Toggle F from 1 → 0
5. **Apply changes simultaneously**:
   - Update E to 0
   - Update F to 0
   - Keep all other cells unchanged (A=0, B=1, C=1, D=0, G=0, H=1, I=1)
6. **Verify boundaries**:
   - No boundary clipping needed for this click (E is not on the rightmost column)

## Cautions
- Ensure all updates use the original board state (011011011)
- Handle boundary cases: If clicked cell is on the rightmost column, no right neighbor to toggle
- Verify neighbor rules are applied only when original value was 1
- Do not apply additional rules for g1/g3 cells

Current observations and environment feedback always override this skill.