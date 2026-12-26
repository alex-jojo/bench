---
name: state-prediction-p02-h20
description: |
  State-Transition Rules for Glyphs in Instance P02
---

# State-Transition Rules for Glyphs in Instance P02

## Glyph g1
**Evidence:**  
- Clicking **A (g1)** when it was **1** (before: `100010000`) caused it to flip to **0** and its **down neighbor D** (from **0** to **1**).  
- Clicking **F (g1)** when it was **0** (before: `010110100`) caused it to flip to **1** with no other changes.  

**Rule:**  
When a **g1** cell is clicked:  
- If the original value is **1**, it flips to **0**, and its **down neighbor** flips (if within bounds).  
- If the original value is **0**, it flips to **1** with no neighbor changes.  

**Application:**  
To apply this rule, check the original value of the clicked **g1** cell. If **1**, toggle itself and its **down neighbor**. If **0**, toggle only itself.  

---

## Glyph g2
**Evidence:**  
- Clicking **C (g2)** when it was **1** (before: `101010000`) caused it to flip to **0**.  
- Clicking **D (g2)** when it was **1** (before: `000110000`) caused it to flip to **0**.  
- Clicking **D (g2)** when it was **0** (before: `010010000`) caused it to flip to **1**.  

**Rule:**  
When a **g2** cell is clicked, it **toggles itself** regardless of its original value. No neighbors are affected.  

**Application:**  
To apply this rule, toggle the clicked **g2** cell's value. No changes to neighbors.  

---

## Glyph g3
**Evidence:**  
- Clicking **G (g3)** when it was **1** (before: `101010110`) caused it to flip to **0**.  
- Clicking **G (g3)** when it was **0** (before: `010110000`) caused it to flip to **1**.  
- Clicking **B (g3)** when it was **1** (before: `010010000`) caused **no change**.  

**Rule:**  
The rule for **g3** is **inconclusive** due to conflicting observations.  
- Clicking **g3** on **1** sometimes toggles the cell (e.g., G in step 1) and sometimes does not (e.g., B in step 5).  
- Clicking **g3** on **0** consistently toggles the cell (e.g., G in step 7).  

**Application:**  
Assume clicking **g3** toggles itself if the original value is **0**, but behavior for **1** is uncertain. Further data is needed to resolve this ambiguity.  

---

### Summary  
- **g1** toggles itself and its down neighbor if original value is **1**, otherwise toggles only itself.  
- **g2** toggles itself unconditionally.  
- **g3** toggles itself when original value is **0**, but behavior for **1** is inconsistent and requires further testing.  

**Unresolved Case:** The behavior of **g3** when clicked on **1** remains unclear due to conflicting observations (steps 1 and 5).
