---
name: state-prediction-p04-h14
description: |
  Skill for Transition Rules in P04 with flipped cell reuse
---

# Skill for Transition Rules in P04

## Glyph-specific Transition Rules

### **g1**  
**Rule**: Clicking a g1 cell triggers [reuse skill: flip-cell-value | when: clicked cell is g1 | provides: cell flip].  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 4: Clicking D (g1, 1) → D flips to 0.  
- Step 6: Clicking I (g1, 1) → I flips to 0.  
**Unresolved Cases**: No observations of g1 being clicked on 0, so behavior for 0 is inferred to follow the same rule (flip).  

---

### **g2**  
**Rule**: Clicking a g2 cell triggers [reuse skill: flip-cell-value | when: clicked cell is g2 | provides: cell flip] **and** flips the cell to its right (if it exists).  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 1: Clicking F (g2, 0) → F flips to 1 (no right neighbor).  
- Step 2: Clicking B (g2, 0) → B and C flip to 1.  
- Step 3: Clicking F (g2, 1) → F flips to 0 (no right neighbor).  
- Step 8: Clicking H (g2, 0) → H and I flip to 1.  
**Unresolved Cases**: No observations of g2 being clicked on 0 with other neighbor effects, but the rule is consistent with all data.  

---

### **g3**  
**Rule**: Clicking a g3 cell triggers [reuse skill: flip-cell-value | when: clicked cell is g3 | provides: cell flip].  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 5: Clicking E (g3, 1) → E flips to 0.  
**Unresolved Cases**: No observations of g3 being clicked on 0, so behavior for 0 is inferred to follow the same rule (flip).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - For **g1** or **g3**: Trigger [reuse skill: flip-cell-value | when: clicked cell is g1/g3 | provides: cell flip].  
   - For **g2**: Trigger [reuse skill: flip-cell-value | when: clicked cell is g2 | provides: cell flip] **and** flip the cell to its right (if it exists).  
4. **Simultaneously update** all affected cells using the original board state.  
5. **Clip at boundaries**: If a neighbor does not exist (e.g., rightmost cell), skip it.  

## Notes  
- The rules are derived from observed transitions in the trajectory.  
- No evidence contradicts the inferred rules.  
- Untested scenarios (e.g., g1/g3 clicked on 0 with neighbor interactions) remain unresolved.  
- The rules apply universally to all boards and goals.  

---  
**Example Prediction**:  
If a g2 cell at position B (row 1, column 2) is clicked when its value is 0, it will trigger [reuse skill: flip-cell-value | when: clicked cell is g2 | provides: cell flip] to flip to 1 and the cell to its right (C) will flip to 1.
