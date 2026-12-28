---
name: state-prediction-p06-h03
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**:  
- **When clicked is 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **When clicked is 1**: Flip the clicked cell to 0. Affect the **right** and **down** neighbors.  
  - For the **right neighbor**:  
    - If the neighbor is 0 → becomes 1.  
    - If the neighbor is 1 → becomes 0.  
  - For the **down neighbor**:  
    - If the neighbor is 0 → becomes 1.  
    - If the neighbor is 1 → remains 1.  

**Evidence**:  
- **Step 2 (click E, g1, 1)**: E (1 → 0), F (1 → 0), H (0 → 1). This matches the rule for right (F) and down (H) neighbors.  
- **Step 3 (click G, g1, 0)**: G (0 → 1). No neighbors affected, confirming the rule for 0.  

---

#### **g2**  
**Rule**:  
- **When clicked is 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **When clicked is 1**: **Unknown** (no observed data).  

**Evidence**:  
- **Step 4 (click H, g2, 0)**: H (0 → 1). No neighbors affected, confirming the rule for 0.  

---

#### **g3**  
**Rule**:  
- **When clicked is 0 or 1**: Flip the clicked cell. No neighbors are affected.  

**Evidence**:  
- **Step 1 (click B, g3, 1)**: B (1 → 0). No neighbors affected.  
- **Step 5 (click F, g3, 0)**: F (0 → 1). No neighbors affected.  

---

### Application Procedure  
1. **For g1**:  
   - If the clicked cell is 0, flip it to 1.  
   - If the clicked cell is 1, flip it to 0 and update the **right** and **down** neighbors as per the rules above.  

2. **For g2**:  
   - If the clicked cell is 0, flip it to 1.  
   - If the clicked cell is 1, **no rule is determined** from the given data.  

3. **For g3**:  
   - Flip the clicked cell regardless of its original value. No neighbors are affected.  

### Unresolved Cases  
- **g2 when clicked is 1**: No data to infer the rule.  
- **g1 when clicked is 1 and neighbors are 1**: Observed in Step 2 (F → 0), but no general rule for all cases.  

This skill is grounded in the observed trajectories and adheres to the problem constraints.
