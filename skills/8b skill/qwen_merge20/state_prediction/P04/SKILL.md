

# Synthesized Skill for Instance P04: Glyph Transition Rules

## **Overview**  
This skill defines the transition rules for glyphs `g1`, `g2`, and `g3` based on observed behavior in trajectory H01. Rules are applied simultaneously using the original board state, with boundary clipping enforced. Unresolved cases are explicitly noted.

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) **before** the click.  
3. **Apply the rule** based on the glyph and value:  
   - **g1**: Toggle the cell itself (always).  
   - **g2**:  
     - If value is **1**, toggle itself and the **right neighbor** (if exists).  
     - If value is **0**, toggle itself only.  
   - **g3**:  
     - If value is **1**, toggle itself and the **left neighbor** (if exists).  
     - If value is **0**, toggle itself and the **right neighbor** (if exists).  
4. **Clip changes at boundaries** (e.g., no action for out-of-bounds neighbors).  
5. **Simultaneously update all cells** using the original board state before the click.  

---

## **Glyph-Specific Rules**  

### **Glyph g1**  
- **Rule**: Always toggle the clicked cell.  
- **Evidence**:  
  - Clicking `D` (g1, 1) → toggled from 1 → 0 (H01, step 4).  
  - Clicking `G` (g1, 0) → toggled from 0 → 1 (H01, step 3).  
  - Clicking `I` (g1, 1) → toggled from 1 → 0 (H01, step 2).  
- **Boundary Handling**: No neighbor toggles observed.  

### **Glyph g2**  
- **Rule**:  
  - **Value 1**: Toggle itself and the **right neighbor** (if exists).  
  - **Value 0**: Toggle itself only.  
- **Evidence**:  
  - Clicking `B` (g2, 1) → toggled `B` (1 → 0) and `C` (0 → 1) (H01, step 1).  
  - Clicking `F` (g2, 0) → toggled `F` (0 → 1) only (H01, step 2).  
- **Boundary Handling**:  
  - Rightmost cells (e.g., `C`, `F`, `I`) toggle only themselves if value is 0.  

### **Glyph g3**  
- **Rule**:  
  - **Value 1**: Toggle itself and the **left neighbor** (if exists).  
  - **Value 0**: Toggle itself and the **right neighbor** (if exists).  
- **Evidence**:  
  - Clicking `C` (g3, 1) → toggled `C` (1 → 0) and `B` (0 → 1) (H01, step 1).  
  - Clicking `E` (g3, 0) → toggled `E` (0 → 1) and `D` (1 → 0) (H01, step 3).  
- **Boundary Handling**:  
  - Leftmost cells (e.g., `A`, `D`, `G`) toggle only themselves if value is 1.  
  - Rightmost cells (e.g., `C`, `F`, `I`) toggle only themselves if value is 0.  

---

## **Unresolved Cases**  
1. **g1 when 0**: No evidence of neighbor toggles (only self toggled).  
2. **g2 when 0**: No evidence of neighbor toggles (only self toggled).  
3. **g3 when 0**: Confirmed to toggle right neighbor (e.g., `E` → `D`).  
4. **g3 when 1**: Confirmed to toggle left neighbor (e.g., `C` → `B`).  
5. **Boundary interactions**:  
   - For `g3` on the left edge (e.g., `A`), only self toggled when value is 1.  
   - For `g2` on the right edge (e.g., `I`), only self toggled when value is 0.  

---

## **Example Application**  
**Initial State**:  
`A=0 (g3), B=1 (g2), C=0 (g3), D=1 (g1), E=1 (g3), F=0 (g2), G=0 (g1), H=0 (g2), I=1 (g1)`  

**Click `E` (g3, value 1)**:  
- Toggle `E` (1 → 0) and `D` (1 → 0).  
**Result**: `D=0, E=0`.  

**Click `B` (g2, value 1)**:  
- Toggle `B` (1 → 0) and `C` (0 → 1).  
**Result**: `B=0, C=1`.  

**Click `I` (g1, value 1)**:  
- Toggle `I` (1 → 0).  
**Result**: `I=0`.  

---

## **Notes**  
- Rules are derived from trajectory H01 and apply to all boards in this instance.  
- Unresolved cases (e.g., `g1`/`g2` when 0) are not contradicted but lack explicit evidence.  
- Boundary handling ensures no out-of-bounds toggles.  

This skill provides a consistent framework for applying transitions while acknowledging gaps in observed behavior.