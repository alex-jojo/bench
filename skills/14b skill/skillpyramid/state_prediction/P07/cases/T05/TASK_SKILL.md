# Predict G2 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph with a known pre-click value (0 or 1) for instance P07

## Possible Strategies
Apply glyph-specific transition rules using pre-click state, considering clicked cell value and neighbor stencil definitions

## Retrieved Lessons
- **state-prediction-p07-h08** provides detailed rules for g2: when clicked with value 1, flips self and right neighbor (if neighbor was 1)
- **self-toggle** confirms basic cell-flip mechanics for g2
- **state-prediction-p07-h17** shows g2 only affects self in some observations, but h08's evidence is more specific to P07

## Execution Checklist
1. Confirm clicked cell is A (row 1, column 1) with glyph g2
2. Verify pre-click value is 1 (from initial observation)
3. Apply rule: 
   - Flip clicked cell (A) from 1 → 0
   - Check right neighbor (B) which is in column 2
   - B's original value is 1 (from board state 110110010)
   - Flip B from 1 → 0
4. Leave all other cells unchanged
5. Construct new board state with simultaneous updates

## Cautions
- Only apply to instance P07
- Do not trigger chained clicks
- Boundary checks: A has no left neighbor, but has right neighbor B
- Rule applies only when clicked cell value is 1 (not 0)

Current observations and environment feedback always override this skill.