---
name: state-prediction-p04-h01
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Rules for g1, g2, g3**
- **Rule for any glyph (g1, g2, g3):**  
  When a cell with the glyph is clicked, it **flips its value** (0 → 1, 1 → 0).  
  **Neighbors are unchanged** regardless of their original values or the glyph.  
  **Board boundaries are respected** (e.g., edge cells have fewer neighbors).  

#### **Supporting Evidence from Trajectory H01**
1. **Clicking H (g2, value 1):**  
   - H flips from 1 → 0.  
   - Neighbors (D, G, I) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

2. **Clicking E (g3, value 1):**  
   - E flips from 1 → 0.  
   - Neighbors (D, F, B, H) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

3. **Clicking C (g3, value 1):**  
   - C flips from 1 → 0.  
   - Neighbors (B, D) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

4. **Clicking D (g1, value 1):**  
   - D flips from 1 → 0.  
   - Neighbors (A, G, E) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

#### **Unresolved Cases**
- **When the clicked cell is 0:**  
  The trajectory does not include clicks on cells with value 0. Thus, the rule for glyphs when the clicked cell is 0 cannot be determined from this data.  
- **Neighbor interactions:**  
  The rules do not specify how neighbors change when the clicked cell is 0 or when neighbors are 0 or 1. This is not tested in the provided trajectory.  

#### **Application Procedure**
To predict the board after a new click:  
1. Identify the glyph of the clicked cell.  
2. Check its original value (before the click).  
3. Flip the clicked cell's value (0 → 1, 1 → 0).  
4. Leave all neighbors unchanged, regardless of their original values.  
5. Ensure boundaries are respected (e.g., edge cells have fewer neighbors).  

#### **Conclusion**
The observed trajectory confirms that clicking any cell with glyph g1, g2, or g3 flips its value. Neighbors are not modified, and the rule applies uniformly across all glyphs. However, untested scenarios (e.g., clicking a 0 or neighbor interactions) remain unresolved.
