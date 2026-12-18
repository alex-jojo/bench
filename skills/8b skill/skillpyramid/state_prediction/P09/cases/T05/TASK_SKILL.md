# Predict Board State for P09  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the next board state after clicking a cell in the P09 benchmark using glyph-specific transition rules.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g1) and value (0).  
2. Apply the g1 rule: flip the clicked cell and its right neighbor (if within bounds).  
3. Compute the new state using the original board values.  

## Retrieved Lessons  
- **glyph-transition-rules-p09**:  
  - For **g1**, clicking a 0 flips the cell and its right neighbor.  
  - All updates use the original board state.  
  - Boundary checks (e.g., no right neighbor for I) are critical.  

## Execution Checklist  
1. **Verify Glyph**: Confirm the clicked cell (E) has glyph **g1**.  
2. **Check Value**: Ensure the clicked cell (E) is **0**.  
3. **Apply Rule**:  
   - Flip **E** (0→1).  
   - Flip **F** (1→0) as its right neighbor.  
4. **Simultaneous Update**: Use original values (011001100) to compute changes.  
5. **Output Result**: New state is **011010100**.  

## Cautions  
- Ensure rules are applied to the **original board state**, not updated values.  
- Verify neighbor interactions (e.g., F is the right neighbor of E).  
- No chained clicks or delayed effects.  

Current observations and environment feedback always override this skill.