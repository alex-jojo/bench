# Unified Glyph Transition Rules for g1, g2, g3  

## Purpose  
Define cell state transitions for glyphs g1, g2, g3 based on clicked cell value (0/1) and neighbor relationships. Applies to 3x3 boards with boundary clipping.  

## Possible Strategies  
1. **Map the board state** to cell values (A=0, B=1, C=0, D=0, E=1, F=0, G=0, H=0, I=1)  
2. **Identify the clicked cell** (H) with glyph g3 and original value 0  
3. **Apply g3 rules**: Always flip the clicked cell (H) regardless of its value  
4. **Verify neighbor interactions**: g3 has no neighbor effects per rules  
5. **Compute simultaneous updates**: Only H changes from 0→1  

## Retrieved Lessons  
- **board-transition-rules-g1g2g3** confirms g3 always flips itself with no neighbor interactions  
- Use original board state (010010001) for all calculations  
- Boundary cells (like H) have no out-of-bounds neighbors to affect  

## Execution Checklist  
- Confirm clicked cell H has glyph g3 and value 0  
- Flip H's value from 0 to 1  
- Leave all other cells unchanged (A=0, B=1, C=0, D=0, E=1, F=0, G=0, I=1)  
- Verify new state is 010010011  

## Cautions  
- Ensure no neighbor interactions are applied to g3  
- Double-check that all updates use the original board state  
- Avoid chaining updates - all changes are simultaneous