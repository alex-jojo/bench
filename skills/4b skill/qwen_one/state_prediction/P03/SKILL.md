

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

**g1:**  
- Clicking a cell with glyph `g1` flips the cell itself.  
- **Evidence:**  
  - In trajectory H03, clicking B (g1) changes B from 0 to 1.  
  - In trajectory H07, clicking H (g1) changes H from 1 to 0.  
  - In trajectory H19, clicking B (g1) changes B from 0 to 1.  
- **Application:** When a `g1` cell is clicked, its value flips (0→1 or 1→0) independently of neighbors.  

**g2:**  
- Clicking a cell with glyph `g2` flips the cell itself.  
- **Evidence:**  
  - In trajectory H01, clicking E (g3) changes E from 1 to 0 (g3 rule).  
  - In trajectory H04, clicking A (g2) changes A from 0 to 1.  
  - In trajectory H05, clicking G (g3) changes G from 1 to 0.  
- **Application:** When a `g2` cell is clicked, its value flips (0→1 or 1→0) independently of neighbors.  

**g3:**  
- Clicking a cell with glyph `g3` flips the cell itself.  
- **Evidence:**  
  - In trajectory H01, clicking E (g3) changes E from 1 to 0.  
  - In trajectory H02, clicking G (g3) changes G from 0 to 1.  
  - In trajectory H05, clicking G (g3) changes G from 1 to 0.  
- **Application:** When a `g3` cell is clicked, its value flips (0→1 or 1→0) independently of neighbors.  

**Unresolved Cases:**  
- No clear differences in neighbor effects were observed across trajectories. All glyphs appear to independently flip the clicked cell's value.  
- No evidence of neighbor-based rules (e.g., flipping adjacent cells) was found in the provided trajectories.  

**Application Procedure:**  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Flip the value of the clicked cell (0→1 or 1→0).  
3. No changes to neighboring cells are triggered by this rule.  
4. Apply the rule simultaneously across the board using the original state before the click.  

**Supporting Evidence:**  
- All trajectories where a cell was clicked (regardless of glyph) resulted in the clicked cell's value flipping.  
- No instances showed changes to neighboring cells, suggesting the rules are purely cell-specific.  

**Note:** This skill assumes that each glyph's rule is to flip the clicked cell's value independently. Further trajectories may reveal additional rules, but the provided data supports this conclusion.