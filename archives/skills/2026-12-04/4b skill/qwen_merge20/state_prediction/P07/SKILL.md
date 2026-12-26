

# Synthesized Skill for Instance P07

## Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) **before the click**.  
3. **Apply the corresponding rule**:  
   - **g1**: Toggle the cell's value (0 ↔ 1).  
   - **g2**: Toggle the cell's value (0 ↔ 1).  
   - **g3**: Toggle the cell's value (0 ↔ 1).  
4. **Apply changes simultaneously** using the original board state (before the click).  
5. **Clip at boundaries**: If the cell is at the edge, only flip the cell itself (no neighbor changes).  

---

## Conditional Rules  

### **Glyph g1**  
- **If the cell is 0**: Flip to 1.  
- **If the cell is 1**: Flip to 0.  
**Supporting Evidence**:  
- Step 2: Clicking I (g1, 0) → 1.  
- Step 5: Clicking G (g1, 0) → 1.  
**Unresolved**: No evidence of neighbor effects.  

### **Glyph g2**  
- **If the cell is 0**: Flip to 1.  
- **If the cell is 1**: Flip to 0.  
**Supporting Evidence**:  
- Step 1: Clicking F (g2, 0) → 1.  
- Step 4: Clicking H (g2, 1) → 0.  
**Unresolved**: No evidence of neighbor effects.  

### **Glyph g3**  
- **If the cell is 0**: Flip to 1.  
- **If the cell is 1**: Flip to 0.  
**Supporting Evidence**:  
- Step 2: Clicking B (g3, 1) → 0.  
- Step 3: Clicking D (g3, 0) → 1.  
**Unresolved**: No evidence of neighbor effects.  

---

## Unresolved Cases  
- **Neighbor Effects**: The problem states that clicking a 0 or 1 may affect neighbors differently, but no trajectory data in the provided sources confirms this. All observed transitions (e.g., H07, H08) show only the clicked cell toggling.  
- **Boundary Behavior**: No rules explicitly handle edge cells (e.g., G, H, I), but the "clip at boundaries" rule implies no neighbor changes for edge cells.  
- **g3 Rule Ambiguity**: Some sources (e.g., H05, H06) suggest g3 affects neighbors when clicked on 1, but this is not confirmed by the trajectory data.  

---

## Notes  
- **Terminal Reward**: A reward of 1 is given if the final board state matches the goal. This aligns with the observed trajectory in H07, where the final state "101111111" matches the goal.  
- **Generalization**: Rules are based on the observed toggling behavior of all glyphs, but some inferences (e.g., neighbor effects) lack empirical validation.  
- **Boundary Conditions**: If a cell is at the edge (e.g., G, H, I), no neighbor changes are applied.  

This skill synthesizes the most supported rules from the sources, resolves conflicts where possible, and highlights uncertainties based on the provided data.