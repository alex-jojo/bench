---
name: state-prediction-p10-h01
description: |
  Skill Output
---

### Skill Output

#### **Glyph g3 (Rules):**
- **Clicked Cell Behavior:** Flips its state (0 → 1, 1 → 0).
- **Neighbor Rules:**  
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor becomes **1**.  
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor remains **1**.  
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor remains **0**.  
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor becomes **0**.  
- **Applicability:** This rule applies to all cells with glyph `g3`, including boundary cases (e.g., corner cells like `I`).

#### **Glyph g2 (Rules):**
- **Clicked Cell Behavior:** Flips its state (0 → 1, 1 → 0).
- **Neighbor Rules:**  
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor remains **1**.  
  - No explicit rules for other neighbor states (e.g., 0/1) are observed in the trajectory.  
- **Applicability:** This rule applies to all cells with glyph `g2`, including boundary cases (e.g., center cell `E`).

#### **Glyph g1 (Rules):**
- **No observed transitions** in the recorded attempts involve `g1` glyphs.  
- **Uncertain behavior:** The rules for `g1` cannot be inferred from the given trajectory.  
- **Applicability:** No evidence is provided to determine the rules for `g1`.

---

### **Supporting Evidence**
- **g3 Rules:**  
  - **Step 1:** Clicking `I` (g3, state 1) flipped it to 0 and changed neighbor `H` (from 0 → 0, 1 → 0).  
  - **Step 2:** Clicking `I` (g3, state 0) flipped it to 1 and changed neighbor `H` (0 → 1).  
  - **Step 4:** Clicking `I` (g3, state 1) flipped it to 0 and changed neighbor `H` (1 → 0).  
- **g2 Rules:**  
  - **Step 3:** Clicking `E` (g2, state 1) flipped it to 0 and left all neighbors unchanged (D, F, B, H remained 1).  
- **g1 Rules:**  
  - No steps involve `g1` glyphs. Initial and final states for `g1` cells (`B`, `D`, `H`) remain unchanged, but this could be due to unobserved rules or boundary behavior.

---

### **Application Procedure**
1. **For g3:**  
   - [reuse skill: cell-flip-operation | when: glyph is g3 | provides: cell flip and neighbor effects]  
   - Click a `g3` cell. If it is **0**, it becomes **1**. If it is **1**, it becomes **0**.  
   - For each neighbor:  
     - If the clicked cell is **1** and the neighbor is **0**, the neighbor remains **0**.  
     - If the clicked cell is **1** and the neighbor is **1**, the neighbor becomes **0**.  
     - If the clicked cell is **0**, neighbors remain unchanged.  
2. **For g2:**  
   - [reuse skill: cell-flip-operation | when: glyph is g2 | provides: cell flip and neighbor effects]  
   - Click a `g2` cell. If it is **0**, it becomes **1**. If it is **1**, it becomes **0**.  
   - For neighbors, if the clicked cell is **1** and the neighbor is **1**, the neighbor remains **1**.  
   - Other neighbor states (e.g., 0/1) are not observed in the trajectory.  
3. **For g1:**  
   - [reuse skill: cell-flip-operation | when: glyph is g1 | provides: cell flip and neighbor effects]  
   - No rules are determined from the given trajectory. Further observations are required to infer behavior.  

---

### **Unresolved Cases**
- **g1 Rules:** The behavior of `g1` glyphs cannot be determined from the provided trajectory.  
- **g3 Neighbor Rules:** The rule for (1,1) neighbors (e.g., `H` in step 4) may depend on the stencil (e.g., "down_right"), but this is not explicitly confirmed.

---

### **Workflow**
1. Identify the glyph of the clicked cell.  
2. [reuse skill: cell-flip-operation | when: glyph is g1/g2/g3 | provides: cell flip and neighbor effects]  
3. Apply neighbor effects based on the glyph's rules.  
4. Update the board using the original state before the click.  

---

### **Verification**
- Confirm the cell's value has flipped (0↔1).  
- Verify neighbor changes match the glyph's defined rules.  

---

### **Constraints / Guardrails**
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Clip at board boundaries; ignore out-of-bounds neighbors.  
- Use the original board state for all calculations.  

---

### **Output**
- The clicked cell's value flipped (0↔1).  
- Neighbor values updated according to the glyph's rules.
