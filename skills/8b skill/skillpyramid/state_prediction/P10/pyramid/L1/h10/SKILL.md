---
name: state-prediction-p10-h10
description: |
  Skill: Cell Toggling by Glyph with Reuse
---

### Skill: Cell Toggling by Glyph with Reuse

#### **Rules for Each Glyph**
- **g1**: Clicking a g1 cell toggles its value (0 ↔ 1).  
- **g2**: Clicking a g2 cell toggles its value (0 ↔ 1).  
- **g3**: Clicking a g3 cell toggles its value (0 ↔ 1).  

#### **Evidence**
1. **g1 Rule**:  
   - **Step 2**: Clicking **B** (g1, value 1) changed it to 0.  
   - **Step 4**: Clicking **H** (g1, value 0) changed it to 1.  
   - **Conclusion**: Clicking a g1 cell toggles its value.  

2. **g2 Rule**:  
   - **Step 1**: Clicking **F** (g2, value 1) changed it to 0.  
   - **Conclusion**: Clicking a g2 cell toggles its value.  

3. **g3 Rule**:  
   - **Step 3**: Clicking **A** (g3, value 0) changed it to 1.  
   - **Conclusion**: Clicking a g3 cell toggles its value.  

#### **Application Procedure**
1. **Identify the Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. [reuse skill: toggle-cell-value | when: clicking a cell | provides: toggle value]  
3. **Boundary Handling**: No additional rules are needed for boundaries; only the clicked cell is toggled.  

#### **Unresolved Cases**
- **Untested Possibility**: Could glyphs have different rules (e.g., toggling adjacent cells)? The evidence does not support this, as all observed changes only affect the clicked cell.  
- **Ambiguity**: The problem mentions glyphs, but the rules appear identical across all glyphs. Further experiments would clarify if glyphs influence behavior beyond toggling.  

#### **Example Prediction**
If a new board has **B** (g1) as 1 and **F** (g2) as 0, clicking **B** would change it to 0, and clicking **F** would change it to 1.
