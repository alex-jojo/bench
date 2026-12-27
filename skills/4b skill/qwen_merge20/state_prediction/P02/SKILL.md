

# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **Glyph g1**
- **Rule**: Clicking a `g1` cell **flips its value** (0 ↔ 1).  
- **Neighbor Effects**: **No neighbors are affected**.  
- **Evidence**:  
  - Clicking `F` (g1, value 0) → 1 (no neighbor changes).  
  - Clicking `A` (g1, value 1) → 0 (no neighbor changes).  
  - Clicking `H` (g1, value 0) → 1 (no neighbor changes).  
- **Unresolved**: Some sources suggest that `g1` affects down neighbors when clicked is 1 (e.g., H11, H12, H17, H18, H19, H20), but this is not confirmed by the provided trajectory.

### **Glyph g2**
- **Rule**: Clicking a `g2` cell **flips its value** (0 ↔ 1).  
- **Neighbor Effects**: **No neighbors are affected**.  
- **Evidence**:  
  - Clicking `E` (g2, value 1) → 0 (no neighbor changes).  
  - Clicking `D` (g2, value 0) → 1 (no neighbor changes).  
  - Clicking `C` (g2, value 1) → 0 (no neighbor changes).  
- **Unresolved**: Some sources suggest that `g2` affects left/right neighbors when clicked is 1 (e.g., H10, H18, H19), but this is not confirmed by the provided trajectory.

### **Glyph g3**
- **Rule**: Clicking a `g3` cell **flips its value** (0 ↔ 1).  
- **Neighbor Effects**:  
  - **If the clicked cell is 1**: Flip the **right neighbor** (if it exists).  
  - **If the clicked cell is 0**: **No neighbors are affected**.  
- **Evidence**:  
  - Clicking `G` (g3, value 1) → 0 and `H` (right neighbor) → 0.  
  - Clicking `I` (g3, value 1) → 0 (no right neighbor).  
  - Clicking `B` (g3, value 0) → 1 (no neighbor changes).  
- **Unresolved**: Some sources suggest that `g3` affects left/down neighbors when clicked is 1 (e.g., H11, H12, H17, H18, H19, H20), but this is not confirmed by the provided trajectory.

---

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule for the glyph**:  
   - **g1**: Flip the clicked cell (0 ↔ 1). No neighbors are affected.  
   - **g2**: Flip the clicked cell (0 ↔ 1). No neighbors are affected.  
   - **g3**:  
     - If the clicked cell is **1**, flip it and the **right neighbor** (if it exists).  
     - If the clicked cell is **0**, flip it only.  
4. **Apply changes simultaneously** using the original board state before the click.  
5. **Clip at boundaries**: Neighbors outside the board are not affected.  

---

## Unresolved Cases

- **g1**:  
  - Some sources suggest that `g1` affects down neighbors when clicked is 1 (e.g., H11, H12, H17, H18, H19, H20), but this is not confirmed by the provided trajectory.  
- **g2**:  
  - Some sources suggest that `g2` affects left/right neighbors when clicked is 1 (e.g., H10, H18, H19), but this is not confirmed by the provided trajectory.  
- **g3**:  
  - Some sources suggest that `g3` affects left/down neighbors when clicked is 1 (e.g., H11, H12, H17, H18, H19, H20), but this is not confirmed by the provided trajectory.  

---

## Terminal Reward

- A recorded attempt earns **1** if the final state matches the goal ("111001110"), otherwise **0**.  

This skill is derived from the observed transitions in the trajectory and acknowledges unresolved cases where conflicting rules exist.