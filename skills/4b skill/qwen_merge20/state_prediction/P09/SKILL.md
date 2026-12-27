

```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3 in Instance P09

## Supported Rules

### **g1**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0). **No neighbors are affected**.  
- **Evidence**:  
  - Multiple sources (H01, H06, H07, H18, H19, H20) consistently report that clicking a g1 cell flips it without affecting neighbors.  
  - Examples: Clicking D (g1, 0 → 1) or E (g1, 1 → 0) in the trajectory results in only the clicked cell changing.  

### **g2**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0). Additionally, the **left neighbor** is **flipped** (regardless of its original state).  
- **Evidence**:  
  - H20 explicitly states that g2 flips the cell and the left neighbor.  
  - H15 and H16 support this rule, with examples showing the left neighbor flips.  
  - Conflicting sources (e.g., H06, H18) suggest no neighbor changes, but H20 and H15 are more specific and supported by the trajectory.  

### **g3**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0). **No neighbors are affected**.  
- **Evidence**:  
  - Multiple sources (H01, H06, H07, H18, H19, H20) report that g3 flips the cell without affecting neighbors.  
  - Examples: Clicking B (g3, 0 → 1) or G (g3, 1 → 0) in the trajectory results in only the clicked cell changing.  

---

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1**: Flip the cell. **No neighbors are modified**.  
   - **g2**: Flip the cell and **flip the left neighbor** (regardless of its original state).  
   - **g3**: Flip the cell. **No neighbors are modified**.  
4. **Update all cells simultaneously** using the original board state before the click.  
5. **Clip at boundaries**: Ignore out-of-bounds neighbors.  

---

## Unresolved Cases

- **g1 and g3**: Some sources (e.g., H02, H08, H16) suggest that g1 or g3 might affect neighbors based on the cell's value or position. However, the majority of sources (H01, H06, H07, H18, H19, H20) confirm that no neighbors are affected. These conflicting rules are **uncertain** and require further observation.  
- **g2**: While H20 and H15 support the rule that g2 flips the cell and the left neighbor, other sources (e.g., H06, H18) suggest no neighbor changes. This discrepancy remains **uncertain** based on the provided trajectory.  

---

## Notes
- The rules are derived from the observed transitions in the trajectory, with the understanding that some edge cases (e.g., corner cells) may require additional testing.  
- The skill is grounded in the majority of sources, but conflicts in the rules are explicitly noted for clarity.  
- Terminal rewards depend on matching the goal state, with no intermediate rewards.  
```