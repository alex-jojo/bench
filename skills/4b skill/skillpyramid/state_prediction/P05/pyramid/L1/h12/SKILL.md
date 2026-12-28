---
name: state-prediction-p05-h12
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**1. g1**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **Down neighbor** (if exists) flips from **0 → 1**.  
  - **Uncertain** due to lack of observed examples.  

**2. g2**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **No neighbors are affected**.  
  - **Uncertain** due to lack of observed examples.  

**3. g3**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **Right neighbor** (if exists) flips from **0 → 1**.  
  - **Uncertain** due to lack of observed examples.  

---

#### **Supporting Evidence**  
- **g1**: Clicking **B** (value 1) flipped it to 0, and neighbors (A=0, C=1, E=0) remained unchanged.  
- **g2**: Clicking **A** (value 1) flipped it to 0, and neighbors (B=1, D=1) remained unchanged.  
- **g3**: Clicking **I** (value 1) flipped it to 0, and neighbor **H** (value 0) remained unchanged.  
- **g3**: Clicking **D** (value 1) flipped it to 0, and neighbors (C=1, E=0, G=0) remained unchanged.  

**Unresolved Cases**:  
- The rules for clicking a cell with value **0** (e.g., g1 on 0, g2 on 0, g3 on 0) are **uncertain**. No observed examples in the trajectory provide data for these scenarios.  

---

#### **Application Procedure**  
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: core state transition logic]
2. Apply glyph-specific rules:
   - **g1**:  
     - If the cell is **0**, flip it to **1** and flip the **down neighbor** (if exists) to **1**.  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
   - **g2**:  
     - If the cell is **0**, flip it to **1** with no neighbor changes.  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
   - **g3**:  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
     - If the cell is **0**, flip it to **1** and flip the **right neighbor** (if exists) to **1**.  
3. **Update all cells simultaneously** using the original board state.  

**Note**: This skill is based solely on the observed trajectory. Rules for clicks on cells with value **0** remain unverified and may differ in untested cases.

--- SKILL 2 ---
name: state-transition-rules-g1-g2-g3
description: Core state-transition rules for glyphs g1, g2, and g3, defining cell flips and neighbor effects based on glyph and cell value.

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implements core state transitions for glyphs g1, g2, and g3, including cell flips and neighbor modifications based on the clicked cell's value and glyph type.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To apply standardized state transitions for all three glyphs.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. Identify the glyph of the clicked cell.
2. Check the clicked cell's original value (0 or 1).
3. Apply glyph-specific rules:
   - **g1**: 
     - If the cell is **0**, flip it to **1** and flip the **down neighbor** (if exists) to **1**.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
   - **g2**: 
     - If the cell is **0**, flip it to **1** with no neighbor changes.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
   - **g3**: 
     - If the cell is **0**, flip it to **1** and flip the **right neighbor** (if exists) to **1**.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
4. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.
- Do not chain clicks or modify cells beyond the defined rules.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
