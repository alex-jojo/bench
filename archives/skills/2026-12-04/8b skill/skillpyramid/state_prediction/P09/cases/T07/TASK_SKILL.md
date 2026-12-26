# Glyph-Specific Toggle Rules for g2 Click  

## Purpose  
Define state-dependent toggle mechanics for g2 glyph with adjacency patterns and boundary constraints when the clicked cell has pre-click value 1.  

## Possible Strategies  
1. Confirm clicked cell (C) has glyph g2 and pre-click value 1  
2. Identify adjacent cells based on g2's value-1 rule (toggle itself and down neighbor)  
3. Apply simultaneous toggles using original board state  
4. Generate updated board state with boundary-aware modifications  

## Retrieved Lessons  
- **state-prediction-p09-glyph-toggle**: Use g2's value-1 rule (toggle self and down neighbor) with strict boundary clipping.  

## Execution Checklist  
- Verify clicked cell (C) has glyph g2 and pre-click value 1  
- Identify down neighbor (F) for cell C (row 1, column 3)  
- Toggle cell C (1→0) and cell F (1→0) based on g2 value-1 rule  
- Maintain other cells (A=1, B=0, D=1, E=1, G=0, H=0, I=1) unchanged  
- Confirm final state: 100110001  

## Cautions  
- Ensure down neighbor (F) exists within grid boundaries  
- Do not apply cascading effects or chained clicks  
- Verify toggles match g2's value-1 rule (self + down) only  
Current observations and environment feedback always override this skill.