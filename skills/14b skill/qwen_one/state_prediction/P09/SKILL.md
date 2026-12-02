

# State Transition Rules for Glyphs g1, g2, and g3

## **g1 Rule**
**Condition:** When a cell with glyph `g1` is clicked, the transition depends on its current value (0 or 1).  
**Changes:**
- **If the clicked cell is 0:** Toggle itself and the cell to the **right** (if it exists).
- **If the clicked cell is 1:** Toggle itself, the cell to the **right** (if it exists), and the cell **below** (if it exists).  
**Edge Cases:** If the clicked cell is on the rightmost column or bottom row, the non-existent neighbors are ignored.  

**Evidence:**
- **H01 Step 2:** Clicking E (g1, 0) toggled E and F (right).
- **H02 Step 1:** Clicking D (g1, 1) toggled D, E (right), and G (below).
- **H05 Step 3:** Clicking D (g1, 1) toggled D, E (right), and G (below).

---

## **g2 Rule**
**Condition:** When a cell with glyph `g2` is clicked, the transition depends on its current value (0 or 1).  
**Changes:**
- **If the clicked cell is 0:** Toggle itself and the cell to the **left** (if it exists).
- **If the clicked cell is 1:** Toggle itself, the cell **above** (if it exists), and the cell to the **left** (if it exists).  
**Edge Cases:** If the clicked cell is on the leftmost column or top row, the non-existent neighbors are ignored.  

**Evidence:**
- **H03 Step 1:** Clicking F (g2, 1) toggled F (self), E (left), and C (above).
- **H04 Step 1:** Clicking C (g2, 0) toggled C (self) and B (left).
- **H05 Step 1:** Clicking C (g2, 0) toggled C (self) and B (left).

---

## **g3 Rule**
**Condition:** When a cell with glyph `g3` is clicked, it **always toggles itself** (0 ↔ 1), regardless of its current value. No other cells are affected.  

**Evidence:**
- **H01 Step 3:** Clicking G (g3, 1) toggled G (self) only.
- **H02 Step 5:** Clicking G (g3, 0) toggled G (self) only.
- **H06 Step 3:** Clicking H (g3, 1) toggled H (self) only.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) before the click.
3. **Apply the corresponding rule** for the glyph and value, toggling the specified cells (self and/or neighbors).
4. **Clip changes at board boundaries** (e.g., no right neighbor for column 3, no above neighbor for row 1).
5. **Apply changes simultaneously** using the original board state before any clicks.  

**Unresolved Cases:**  
- No counterexamples were found for the rules. All observed transitions align with the inferred rules.  
- No evidence suggests that the rules depend on other factors (e.g., neighboring glyphs or global state).