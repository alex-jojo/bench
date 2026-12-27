

```markdown
### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: When clicked, the cell **flips** (0 becomes 1 and 1 becomes 0). **No neighbors are affected**.  
**Applicability**: Applies to any cell with glyph g1.  
**Evidence**:  
- Trajectory H01: Clicking I (g1, value 1) → I flips to 0; neighbor H (1) remains 1.  
- Trajectory H04: Clicking C (g1, value 0) → C flips to 1; neighbors B (0) and D (0) remain unchanged.  
- Trajectory H07: Clicking G (g1, value 1) → G flips to 0; neighbors F (0) and H (1) remain unchanged.  

---

#### **g2**  
**Rule**: When clicked, the cell **flips** (0 becomes 1 and 1 becomes 0). **No neighbors are affected**.  
**Applicability**: Applies to any cell with glyph g2.  
**Evidence**:  
- Trajectory H02: Clicking A (g2, value 1) → A flips to 0; neighbor B (0) remains 0.  
- Trajectory H06: Clicking A (g2, value 1) → A flips to 0; neighbor B (1) remains 1.  
- Trajectory H07: Clicking F (g2, value 0) → F flips to 1; neighbors E (0) and G (0) remain unchanged.  

---

#### **g3**  
**Rule**: When clicked, the cell **flips**. If the **left neighbor** is 1, it **flips to 0**; if the left neighbor is 0, it **remains 0**.  
**Applicability**: Applies to any cell with glyph g3.  
**Evidence**:  
- Trajectory H04: Clicking B (g3, value 1) → B flips to 0; left neighbor A (1) flips to 0.  
- Trajectory H06: Clicking E (g3, value 1) → E flips to 0; left neighbor D (0) remains 0.  
- Trajectory H07: Clicking B (g3, value 1) → B flips to 0; left neighbor A (0) remains 0.  

---

### **Unresolved Cases**  
- **Boundary conditions**: For cells on the edge (e.g., I, A, etc.), the rule for g3 applies only to the left neighbor if it exists.  
- **Non-left neighbor effects**: No evidence suggests g3 affects other neighbors (e.g., down, right).  
- **Multiple clicks**: The rules apply independently for each click, even if the same cell is clicked multiple times.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Apply the rule**:  
   - **g1/g2**: Flip the cell. No changes to neighbors.  
   - **g3**: Flip the cell. If the left neighbor is 1, flip it to 0.  
4. **Update the board** using the original state before the click.  
5. **Repeat** for all clicks in the sequence.  
```