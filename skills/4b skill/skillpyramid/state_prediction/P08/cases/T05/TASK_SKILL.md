# Predict Board After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (H) and confirm its glyph (g3) and value (1).  
2. Apply the transition rule for glyph g3: flip the clicked cell's value (1 → 0).  
3. Update the clicked cell and its neighbors using the neighbor_table.  
4. Generate the final board state.  

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.  
- **state-prediction-p08-h17**: Glyphs g1/g2/g3 flip the clicked cell independently of neighbors.  
- **state-prediction-p08-h20**: No neighbor effects observed for g3; only the clicked cell is modified.  

## Execution Checklist
1. **Locate the clicked cell**: H (row 3, column 2) has glyph g3 and value 1.  
2. **Flip the clicked cell**: Change H from 1 → 0.  
3. **Check neighbors**: No neighbor modifications (clipped at boundaries, no chained clicks).  
4. **Generate final board**: Replace H in "111000011" with 0 → "111000001".  

## Cautions
- Assumes the neighbor_table for g3 follows standard flip logic (no neighbor changes).  
- No chained clicks or boundary effects.  
- Terminal reward is independent of neighbor changes.  

Current observations and environment feedback always override this skill.