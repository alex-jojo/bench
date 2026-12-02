

# Synthesized Skill for Instance P01

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's value** (0 or 1) **before** the click using the original board state.
3. **Apply the glyph-specific rule** based on the pre-click value.
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).
5. **Apply changes simultaneously** to all affected cells using the original board state.
6. **Do not trigger chained clicks** (e.g., toggling a cell that would activate another rule).

---

## Glyph-Specific Rules

### **g1 (Buttons A, H, I)**
- **If value is 0**: Toggle to 1.  
- **If value is 1**: Toggle to 0.  
- **No neighboring cells are affected**.  
- **Evidence**: Consistent across all trajectories (e.g., H01, H03, H06, H14).  
- **Unresolved**: No observed neighbor effects, but the problem statement suggests potential state-dependent neighbor interactions (0 vs. 1) remain untested.

### **g2 (Buttons E, F, G)**
- **If value is 0**: Toggle itself to 1.  
- **If value is 1**: Toggle itself to 0 **and** the cell to its **right** (if in bounds).  
- **Evidence**: Supported by H06 (right neighbor toggle for g2=1), H14 (directional toggle based on value), and H15.  
- **Unresolved**: Behavior when clicking a g2 cell with value 0 is untested (some sources like H01 and H03 suggest no neighbor effects, but H14 and H15 imply directional toggling based on value).

### **g3 (Buttons B, C, D)**
- **If value is 0**: Toggle itself to 1.  
- **If value is 1**: Toggle itself to 0 **and** the cell to its **left** (if in bounds).  
- **Evidence**: Confirmed in H03 (left neighbor toggle for g3=1), H04 (left neighbor toggle for g3=1), H14 (left neighbor toggle for g3=1), and H15.  
- **Unresolved**: Behavior when clicking a g3 cell with value 0 is untested (some sources like H01 and H03 suggest no neighbor effects, but H03 and H04 explicitly mention left neighbor toggles for g3=1).

---

## Conditional Rules

| Glyph | Pre-Click Value | Action | Neighbor Impact |
|-------|------------------|--------|------------------|
| g1    | 0                | Toggle to 1 | None |
| g1    | 1                | Toggle to 0 | None |
| g2    | 0                | Toggle to 1 | None |
| g2    | 1                | Toggle to 0 + right neighbor | Right neighbor (if exists) |
| g3    | 0                | Toggle to 1 | None |
| g3    | 1                | Toggle to 0 + left neighbor | Left neighbor (if exists) |

---

## Unresolved Cases
- **g1**: No evidence of neighbor effects (problem statement implies potential state-dependent neighbor interactions for 0 vs. 1).  
- **g2**: Behavior when clicking a g2 cell with value 0 (some sources suggest no neighbor effects, others imply directional toggling).  
- **g3**: Behavior when clicking a g3 cell with value 0 (some sources suggest no neighbor effects, others imply directional toggling for 1).

---

## Notes
- **Boundary Handling**: Neighbor toggles are clipped at board edges (e.g., leftmost column has no left neighbor, rightmost column has no right neighbor).  
- **Simultaneity**: All changes are applied based on the original board state before the click.  
- **No Chained Clicks**: Rules apply only to the clicked cell and its immediate neighbors (if applicable), without triggering further actions.  

This skill is derived from the most consistent and well-supported rules across all 20 trajectories. Unresolved cases are explicitly noted for clarity and further testing.