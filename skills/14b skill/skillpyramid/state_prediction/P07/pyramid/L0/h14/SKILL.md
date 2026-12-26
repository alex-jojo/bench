---
name: state-prediction-p07-h14
description: |
  Transition Rules for Glyphs in Instance P07
---

# Transition Rules for Glyphs in Instance P07

## Glyph g1
**Evidence**:  
- **Step 2**: Clicking **I** (g1) when it was `0` flipped it to `1`. No other cells changed.  
- **Observation**: No neighbor changes occurred when clicking g1.  

**Rule**:  
Clicking a `g1` cell toggles its state (0 ↔ 1). **No effect on neighbors**.  

**Uncertainty**:  
No evidence exists for clicking a `g1` cell that is `1`. However, the toggle behavior is inferred from the observed `0 → 1` change.  

---

## Glyph g2  
**Evidence**:  
- **Step 1**: Clicking **F** (g2) when it was `0` flipped it to `1`. No other cells changed.  

**Rule**:  
Clicking a `g2` cell toggles its state (0 ↔ 1). **No effect on neighbors**.  

**Uncertainty**:  
No evidence exists for clicking a `g2` cell that is `1`. The toggle behavior is inferred from the observed `0 → 1` change.  

---

## Glyph g3  
**Evidence**:  
- **Step 3**: Clicking **E** (g3) when it was `0` flipped it to `1`. Neighbors **D** and **H** (both `0`) also flipped to `1`.  
- **Step 4**: Clicking **E** (g3) when it was `1` flipped it to `0`. No neighbors changed.  
- **Step 5**: Clicking **B** (g3) when it was `1` flipped it to `0`. No neighbors changed.  

**Rule**:  
Clicking a `g3` cell toggles its state (0 ↔ 1).  
- **If the clicked cell is `0`**: Flip all **neighbors** that are `0` to `1`.  
- **If the clicked cell is `1`**: No effect on neighbors.  

**Application Procedure**:  
1. Toggle the clicked cell (0 ↔ 1).  
2. If the clicked cell was `0`, check each neighbor:  
   - If the neighbor was `0`, flip it to `1`.  
   - If the neighbor was `1`, leave it unchanged.  
3. Apply changes **simultaneously** using the original board state.  

**Uncertainty**:  
No evidence exists for clicking a `g3` cell that is `0` with neighbors in other states (e.g., `1`). The rule assumes only `0` neighbors are flipped.  

---

## Summary  
- **g1** and **g2** toggle themselves only.  
- **g3** toggles itself and flips `0` neighbors when clicked while `0`.  
- All rules apply **independently of the goal** and **without chained clicks**.  
- Trajectory **H14** provides direct evidence for these rules.
