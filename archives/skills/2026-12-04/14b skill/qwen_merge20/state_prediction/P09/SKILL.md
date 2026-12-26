

# Synthesized Skill for Instance P09

## Glyph g1
**Rule:**  
When a `g1` cell is clicked:  
- **If the cell is 0**, toggle **itself** and the **cell to the right** (if within bounds).  
- **If the cell is 1**, toggle **itself** and the **cell to the right** (if within bounds).  

**Evidence:**  
- **Step 1 (click D, g1=1):** Toggled D (1→0) and E (1→0).  
- **Step 3 (click E, g1=0):** Toggled E (0→1) and F (0→1).  
- **Step 4 (click E, g1=1):** Toggled E (1→0) and F (1→0).  

**Application:**  
- Check the clicked cell's value before the click.  
- If **0 or 1**, toggle the cell and its right neighbor (if within bounds).  
- Changes are applied simultaneously using the original board state.  

**Unresolved Cases:**  
- Some sources suggest toggling the **cell below** (e.g., H04, H08) when the cell is 1, but this is not consistent with the majority of observations. Further validation is needed for edge cases (e.g., bottom row, rightmost column).  

---

## Glyph g2
**Rule:**  
When a `g2` cell is clicked:  
- **If the cell is 0**, toggle **itself** and the **cell to the left** (if within bounds).  
- **If the cell is 1**, toggle **itself** and the **cell to the left** (if within bounds).  

**Evidence:**  
- **Step 2 (click F, g2=0):** Toggled F (0→1) and E (0→1).  
- **Step 6 (click C, g2=1):** Toggled C (1→0) and B (0→1).  

**Application:**  
- Check the clicked cell's value before the click.  
- If **0 or 1**, toggle the cell and its left neighbor (if within bounds).  
- Changes are applied simultaneously using the original board state.  

**Unresolved Cases:**  
- Some sources suggest toggling the **cell above** (e.g., H10, H20) when the cell is 0, but this is not consistent with most observations. Further validation is required to confirm or reject this behavior.  
- The effect of clicking a `g2` cell with value **1** is partially supported but not fully confirmed due to conflicting data.  

---

## Glyph g3
**Rule:**  
When a `g3` cell is clicked, toggle **only itself** (0 ↔ 1).  

**Evidence:**  
- **Step 2 (click B, g3=0):** Toggled B (0→1).  
- **Step 4 (click G, g3=1):** Toggled G (1→0).  

**Application:**  
- Toggle the clicked cell only, regardless of its value.  
- No neighboring cells are affected.  

**Unresolved Cases:**  
- A few sources suggest toggling the **cell to the right** (e.g., H13, H19) when the cell is 0 or the **cell to the left** when the cell is 1, but these are not supported by the majority of observations.  

---

## Application Procedure  
1. **Identify the clicked cell's glyph and pre-click value** (0 or 1).  
2. **Apply the corresponding rule** for the glyph:  
   - **g1**: Toggle self and right neighbor (if in bounds).  
   - **g2**: Toggle self and left neighbor (if in bounds).  
   - **g3**: Toggle self only.  
3. **Clip changes at board boundaries** (e.g., no action for out-of-bounds neighbors).  
4. **Apply all changes simultaneously** using the original board state.  

**Notes:**  
- Rules apply independently of the goal and remaining clicks.  
- No chained clicks are triggered (e.g., a change caused by one click does not automatically trigger another).  
- Unresolved cases (e.g., g1/g2 behavior on 1, g2 toggling above cell) require further validation.  

---

## Summary of Supported Rules  
- **g1**: Toggle self and right (0 or 1).  
- **g2**: Toggle self and left (0 or 1).  
- **g3**: Toggle self only.  

**Unresolved Cases:**  
- g1: Toggling the **cell below** when 1 (H04, H08).  
- g2: Toggling the **cell above** when 0 (H10, H20).  
- g2: Behavior when value is 1 (inconsistent evidence).  

This skill is based on the majority of observed transitions and applies to new tasks from this instance.