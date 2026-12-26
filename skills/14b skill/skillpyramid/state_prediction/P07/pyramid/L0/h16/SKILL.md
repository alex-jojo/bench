---
name: state-prediction-p07-h16
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### **Glyph g1**
- **Observed Behavior**:  
  Clicking a `g1` cell with value **0** flips it to **1**. No other cells change.  
  - **Evidence**:  
    - In step 2 of trajectory H16, clicking `I` (g1, value 0) changed it to 1. No other cells changed.  
  - **Application**:  
    When a `g1` cell is clicked and its original value is **0**, flip it to **1**.  

#### **Glyph g2**
- **Observed Behavior**:  
  Clicking a `g2` cell with value **1** flips it to **0**. No other cells change.  
  - **Evidence**:  
    - In steps 7 and 8 of trajectory H16, clicking `H` and `F` (both g2, value 1) flipped them to 0. No other cells changed.  
  - **Application**:  
    When a `g2` cell is clicked and its original value is **1**, flip it to **0**.  

#### **Glyph g3**
- **Observed Behavior**:  
  - **When clicked on 1**:  
    - Flips the **clicked cell** from 1 to 0.  
    - Also flips the **left neighbor** (if it exists) to the opposite value.  
  - **When clicked on 0**:  
    - **Uncertain**: In one case (step 1), clicking a `g3` cell (value 0) flipped it to 1. In another (step 6), it had no effect. This suggests the rule depends on the **neighbors' original values**, but insufficient data exists to determine the exact condition.  
  - **Evidence**:  
    - **Step 3**: Clicking `B` (g3, value 1) flipped it to 0 and its left neighbor `A` (value 0) to 1.  
    - **Step 1**: Clicking `D` (g3, value 0) flipped it to 1.  
    - **Step 6**: Clicking `D` (g3, value 0) had no effect.  
  - **Application**:  
    - If a `g3` cell is clicked and its original value is **1**, flip it to 0 and flip the **left neighbor** (if it exists).  
    - If clicked on **0**, the effect is **uncertain** and depends on the neighbors' values (e.g., possibly requiring an odd number of 1s in neighbors, but this is speculative).  

---

### **Summary of Uncertainty**
- The rule for `g3` when clicked on **0** is **not fully determined** by the given trajectory. The conflicting results (flip vs. no flip) suggest the rule depends on the **neighbors' original values**, but further data is needed to define the exact condition.  
- All other rules (g1, g2) are supported by consistent observations.  

This skill applies to future tasks involving the same glyphs and board layout. For `g3` on **0**, proceed with caution and re-evaluate if additional observations are available.
