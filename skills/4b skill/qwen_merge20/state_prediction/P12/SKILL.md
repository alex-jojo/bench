

# Skill: State-Transition Rules for Glyphs g1, g2, and g3 (Instance P12)

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's state** (0 or 1) before the click.  
3. **Flip the clicked cell** (0 → 1 or 1 → 0).  
4. **No neighbors are affected** (stencil "self").  
5. **Apply changes simultaneously** using the original board state.  
6. **Clip at boundaries**: If a neighbor is out of bounds, it remains unchanged.  

---

## **Conditional Rules**
### **Glyph g1**
- **Rule**: When clicked, the cell flips (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Clicking **B (g1, 1)** → flips to 0.  
  - Clicking **F (g1, 1)** → flips to 0.  
  - Clicking **I (g1, 0)** → flips to 1.  
- **Unresolved**: No neighbor changes observed in the trajectory (e.g., step 4: clicking F (g1, 1) flips F to 0 with no neighbor changes).  

### **Glyph g2**
- **Rule**: When clicked, the cell flips (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Clicking **A (g2, 0)** → flips to 1.  
  - Clicking **D (g2, 1)** → flips to 0.  
- **Unresolved**: No neighbor changes observed in the trajectory (e.g., step 2: clicking E (g2, 0) flips E to 1 with no neighbor changes).  

### **Glyph g3**
- **Rule**: When clicked, the cell flips (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Clicking **G (g3, 0)** → flips to 1.  
  - Clicking **H (g3, 1)** → flips to 0.  
- **Unresolved**: No neighbor changes observed in the trajectory (e.g., step 1: clicking G (g3, 1) flips G to 0 with no neighbor changes).  

---

## **Unresolved Cases**
- **g1, g2, g3**: All glyphs flip the clicked cell independently of their state (0 or 1). No neighbor changes are observed in the trajectory.  
- **Conflict**: Some sources (e.g., H01, H06, H07) suggest that certain glyphs affect neighbors, but these rules are not supported by the observed steps in the instance.  
- **Boundary Conditions**: The rules assume that neighbors are unaffected if they are out of bounds.  

---

## **Terminal Reward**
- A terminal reward of **1** is given if the final board matches the goal.  
- No intermediate rewards are provided.  

---

## **Summary**
- **All glyphs (g1, g2, g3)** flip the clicked cell (0 → 1 or 1 → 0) without affecting neighbors.  
- **Neighbor effects** are not observed in the trajectory and are considered uncertain.  
- **Rules apply independently** of the goal or remaining clicks.  

This skill is derived from the observed trajectory and assumes that all glyphs follow the same rule: flipping the clicked cell without affecting neighbors.