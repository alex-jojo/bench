

# Synthesized Skill for Instance P01: Glyph Transition Rules

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** before the click (0 or 1).  
3. **Toggle the clicked cell's value** (0 ↔ 1).  
4. **Leave all other cells unchanged**.  
5. **Apply changes simultaneously** using the original board state.  
6. **Clip at board boundaries** (e.g., no left/right/up/down cells for edge/corner cells).  

---

## Conditional Rules
### Glyph g1 (Buttons A, H, I)
- **Rule**: Clicking a g1 cell always toggles its own value (0 ↔ 1).  
- **Evidence**:  
  - Clicking H (g1, 0) → toggles to 1 (step 2).  
  - Clicking H (g1, 1) → toggles to 0 (step 6).  
  - Clicking I (g1, 0) → toggles to 1 (step 7).  
- **Neighbor Effects**: No evidence of neighbor interactions.  

### Glyph g2 (Buttons E, F, G)
- **Rule**: Clicking a g2 cell always toggles its own value (0 ↔ 1).  
- **Evidence**:  
  - Clicking E (g2, 0) → toggles to 1 (step 1).  
  - Clicking G (g2, 1) → toggles to 0 (step 3).  
- **Neighbor Effects**: No evidence of neighbor interactions.  

### Glyph g3 (Buttons B, C, D)
- **Rule**: Clicking a g3 cell always toggles its own value (0 ↔ 1).  
- **Evidence**:  
  - Clicking D (g3, 1) → toggles to 0 (step 4).  
  - Clicking B (g3, 0) → toggles to 1 (step 5).  
- **Neighbor Effects**: No evidence of neighbor interactions.  

---

## Unresolved Cases
1. **Neighbor Interactions**:  
   - The problem statement suggests that clicking a 0 or 1 of the same glyph may affect neighboring cells differently, but **no evidence** in the provided trajectory confirms this.  
   - All observed transitions only toggle the clicked cell itself.  

2. **Boundary Behavior**:  
   - No data exists for edge/corner cells (e.g., A, G, H, I) to confirm how rules apply when neighbors are absent.  
   - Assumption: Clicking a cell at the edge only toggles the cell itself (no neighbor toggles).  

3. **State-Dependent Rules**:  
   - Some sources imply that the cell's state before the click might influence neighbor interactions (e.g., g3 toggles left neighbor when 1).  
   - **No evidence** supports these claims in the provided data.  

---

## Notes
- **Consistency**: All glyphs follow the same base rule: clicking toggles the clicked cell's value.  
- **Generalization**: This rule applies to any board state, regardless of the goal or remaining clicks.  
- **Terminal Reward**: A recorded attempt earns reward 1 if the final state matches the goal, 0 otherwise.  

This skill is derived from the provided trajectory and applies to the given instance. Unresolved cases may require further observations for confirmation.