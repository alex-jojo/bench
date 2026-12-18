# Unified Glyph Transition Rules for g1, g2, g3  

## Purpose  
Define cell state transitions for glyphs g1, g2, g3 based on clicked cell value (0/1) and neighbor relationships. Applies to 3x3 boards with boundary clipping.  

## Possible Strategies  
1. **Identify Glyph**: Confirm the clicked cell (B) has glyph `g1`  
2. **Check Value**: Verify the clicked cell's original value is `1`  
3. **Apply g1 Rules**:  
   - Flip clicked cell (B) from `1` to `0`  
   - Flip right neighbor (C) from `0` to `1`  
4. **Boundary Handling**: Ensure right neighbor (C) exists within grid bounds  
5. **Simultaneous Updates**: Apply changes using original board state  

## Retrieved Lessons  
- **board-transition-rules-g1g2g3**: Use value-dependent neighbor interactions for g1 transitions. For value=1, flip self and right neighbor.  

## Execution Checklist  
- Confirm clicked cell (B) has glyph `g1`  
- Verify original value of B is `1`  
- Flip B to `0` (original value 1 → flip)  
- Flip C to `1` (original value 0 → flip)  
- Leave all other cells unchanged (A, D, E, F, G, H, I retain original values)  
- Ensure no out-of-bounds neighbor operations  

## Cautions  
- Value-dependent effects require using original board state for calculations  
- Neighbor interactions depend on clicked cell's original value (1 in this case)  
- No chaining or sequential updates - all changes are simultaneous  
- Boundary cells (e.g., C is valid here) must have existing neighbors to affect  

Current observations and environment feedback always override this skill.