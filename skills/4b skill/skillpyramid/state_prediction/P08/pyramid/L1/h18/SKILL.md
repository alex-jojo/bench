---
name: state-prediction-p08-h18
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking B (g1, value 0) in step 6 flips it to 1.  
- No evidence for g1 being clicked on 1, but the rule is inferred based on the flip behavior.  

**g2**  
- **When clicked on 1**: The cell flips to 0.  
- **When clicked on 0**: The cell flips to 1.  
**Evidence**:  
- Clicking D (g2, value 1) in step 1 flips it to 0.  
- No evidence for g2 being clicked on 0, but the rule is inferred based on the flip behavior.  

**g3**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking F (g3, value 1) in step 2 flips it to 0.  
- Clicking A (g3, value 0) in step 7 flips it to 1.  

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1) before the click.  
3. [reuse skill: cell-flip-atomic | when: clicking a g1/g2/g3 cell | provides: flips clicked cell's value (0↔1)]  
4. **No neighbors are affected** (clipped at boundaries, no chained clicks).  

#### **Unresolved Cases**  
- **g1, g2, g3** rules are inferred based on single examples (e.g., g1 clicked on 0).  
- The problem states that rules depend on both the clicked cell and neighbor values, but **no neighbor changes** were observed in the trajectory. This suggests the neighbor_table entries are all 0 (no changes), but this is untested.  
- The rule for g1/g2/g3 is **always to flip the clicked cell**, regardless of its original value.  

#### **Supported Rules**  
- **g1, g2, g3** all flip the clicked cell (0 → 1 or 1 → 0) when clicked.  
- **No neighbor changes** observed in the trajectory, implying neighbor_table entries are 0 for all (clicked, neighbor) pairs.  

#### **Terminal Reward**  
- **1** if the final board matches the goal (e.g., "101010000" in the example).  
- **0** otherwise.  

This skill applies to all boards and goals, based on the observed behavior in the provided trajectory.
