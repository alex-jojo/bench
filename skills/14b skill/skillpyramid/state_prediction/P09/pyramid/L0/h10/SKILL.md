---
name: state-prediction-p09-h10
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, original value 1) flipped only E (from 1 to 0).  
- Clicking **D** (g1, original value 1) flipped D and E (from 1 to 0).  
- Clicking **I** (g1, original value 0) flipped only I (from 0 to 1).  

**Rule:**  
When **g1** is clicked:  
- If the clicked cell is **1**, it flips the clicked cell and its **right neighbor** (if within bounds).  
- If the clicked cell is **0**, it flips only the clicked cell.  

**Application:**  
For a clicked cell with glyph **g1**:  
- If original value is **1**, flip the clicked cell and its right neighbor.  
- If original value is **0**, flip only the clicked cell.  

**Unresolved Cases:**  
- Inconsistent behavior for g1 when clicked on 1 (e.g., why clicking E did not flip F in H10's first step but clicking D did flip E). This may require more data to resolve.  

---

## Glyph g2  
**Evidence:**  
- Clicking **F** (g2, original value 0) flipped F, its **upper neighbor** (C), and **left neighbor** (E) from 0 to 1 (step 2 of H10).  
- Clicking **F** (g2, original value 0) again later flipped only F (step 7 of H10).  

**Rule:**  
When **g2** is clicked:  
- If the clicked cell is **0**, it flips the clicked cell, its **upper neighbor**, and **left neighbor** (if within bounds).  
- If the clicked cell is **1**, the rule is untested.  

**Application:**  
For a clicked cell with glyph **g2**:  
- If original value is **0**, flip the clicked cell, upper, and left neighbors.  
- If original value is **1**, the effect is unknown (no evidence).  

**Unresolved Cases:**  
- Inconsistent behavior when clicking g2 on 0 (e.g., why step 7 flipped only F while step 2 flipped C, E, and F). This may depend on neighbor values (e.g., flipping only if neighbors are 0).  

---

## Glyph g3  
**Evidence:**  
- Clicking **B** (g3, original value 0) had **no effect** on the board (step 6 of H10).  

**Rule:**  
When **g3** is clicked:  
- If the clicked cell is **0**, it may **not affect any cells** (e.g., no flips).  
- If the clicked cell is **1**, the rule is untested.  

**Application:**  
For a clicked cell with glyph **g3**:  
- If original value is **0**, do nothing.  
- If original value is **1**, the effect is unknown.  

**Unresolved Cases:**  
- No evidence for g3 when clicked on 1. The lack of change when clicking B (g3, 0) suggests it may have no effect, but this requires further testing.  

---

## Summary  
- **g1** flips itself and its right neighbor when clicked on 1, or itself when clicked on 0.  
- **g2** flips itself, upper, and left neighbors when clicked on 0 (but behavior may depend on neighbor values).  
- **g3** has no observed effect when clicked on 0, and no data for 1.  

**Unresolved:**  
- Inconsistent behavior for g1 and g2 requires further observations to confirm rules.
