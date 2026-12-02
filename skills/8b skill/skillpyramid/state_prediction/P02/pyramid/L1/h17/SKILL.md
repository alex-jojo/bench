---
name: state-prediction-p02-h17
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles its value using the `toggle-cell` operation.  
**Evidence**:  
- **Step 6**: Clicking F (g1, value 0) changes F from 0 to 1.  
- **Step 7**: Clicking C (g1, value 0) changes C from 0 to 1.  
- **Step 1**: Clicking E (g2, not g1) is irrelevant.  
**Uncertainty**: No examples of clicking g1 cells with value 1. The rule assumes toggling applies regardless of state.  

#### **Glyph g2**  
**Rule**: Clicking a g2 cell toggles its value using the `toggle-cell` operation. If the cell was 1 before the click, adjacent cells (orthogonal) are also toggled.  
**Evidence**:  
- **Step 1**: Clicking E (g2, value 1) toggles E from 1 to 0.  
- **Step 2**: Clicking D (g2, value 0) toggles D from 0 to 1.  
- **Step 3**: Clicking E (g2, value 0) toggles E from 0 to 1.  
- **Step 4**: Clicking C (g2, value 1) toggles C from 1 to 0 and D (adjacent) from 0 to 1.  
- **Step 5**: Clicking D (g2, value 1) toggles D from 1 to 0.  
**Unresolved**: The adjacency in Step 4 (C toggling D) may be an error or a special rule for g2.  

#### **Glyph g3**  
**Rule**: Assume toggling its value using the `toggle-cell` operation (based on g1/g2 patterns), but verify with additional data.  
**Evidence**:  
- **Initial state**: B (g3, 1), G (g3, 0), I (g3, 1).  
- **No clicks** on g3 cells in the trajectory.  
**Uncertainty**: Rules for g3 are not determined. They may follow similar patterns (e.g., toggling itself) but require further observation.  

---

### **Application Procedure**  
1. **For g1**:  
   [reuse skill: toggle-cell | when: g1 cell is clicked | provides: toggles cell value]  
   - Toggle the clicked g1 cell's value (0 ↔ 1).  

2. **For g2**:  
   [reuse skill: toggle-cell | when: g2 cell is clicked | provides: toggles cell value]  
   - If the cell was 1 before the click, toggle adjacent cells (orthogonal).  
   - If the cell was 0, only toggle itself.  

3. **For g3**:  
   [reuse skill: toggle-cell | when: g3 cell is clicked | provides: toggles cell value]  
   - Assume toggling itself (based on g1/g2 patterns).  

**Boundary Handling**: Clipping at board edges (e.g., no toggles for cells on the edge if their adjacent cells are out-of-bounds).  

**Unresolved Cases**:  
- The adjacency in Step 4 (C toggling D) may be an error or a special rule for g2.  
- No data for g3 transitions.  

This skill applies to the given instance but may require refinement for other boards.
