---
name: state-prediction-p01-h12
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Evidence**:  
- Clicking **I** (g1) when it was `0` flipped it to `1` (Trajectory H12, step 5).  
- No other observations of g1 being clicked when it was `1`.  

**Rule**:  
- When a **g1** cell is `0`, clicking it **flips it to `1`**.  
- **Unresolved**: The effect of clicking a **g1** cell that is `1` is not observed in the trajectory.  

---

#### Glyph g2  
**Evidence**:  
- Clicking **E** (g2) when it was `0` flipped it to `1` (Trajectory H12, step 1).  
- No other observations of g2 being clicked when it was `1`.  

**Rule**:  
- When a **g2** cell is `0`, clicking it **flips it to `1`**.  
- **Unresolved**: The effect of clicking a **g2** cell that is `1` is not observed in the trajectory.  

---

#### Glyph g3  
**Evidence**:  
1. **Clicking C (g3) when it was `0`**:  
   - Flipped **C** from `0` to `1` (Trajectory H12, step 3).  
2. **Clicking C (g3) when it was `1`**:  
   - Flipped **C** from `1` to `0` and **B** from `1` to `0` (Trajectory H12, step 4).  
3. **Clicking D (g3) when it was `1`**:  
   - Flipped **D** from `1` to `0` (no left neighbor, so no other changes) (Trajectory H12, step 2).  

**Rule**:  
- When a **g3** cell is `0`, clicking it **flips it to `1`**.  
- When a **g3** cell is `1`, clicking it **flips it to `0`** and **flips its left neighbor** (if it exists) to the opposite of its original value.  

---

### Application Procedure  
1. **For g1 or g2**:  
   - If the clicked cell is `0`, flip it to `1`.  
   - If the clicked cell is `1`, the effect is **unknown** (no evidence).  

2. **For g3**:  
   - If the clicked cell is `0`, flip it to `1`.  
   - If the clicked cell is `1`, flip it to `0` and flip its **left neighbor** (if it exists) to the opposite of its original value.  

**Note**: All changes are applied **simultaneously** using the original board state. Neighbors are clipped at board boundaries (e.g., column 1 has no left neighbor). No chained clicks are triggered.
