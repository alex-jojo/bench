---
name: state-prediction-p06-h12
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **Glyph g1 Transition Rule**
- **When clicked cell is 0**: Flip the clicked cell, its **right neighbor**, and its **diagonally down-right neighbor** (if they exist).  
- **When clicked cell is 1**: Flip only the clicked cell.  
- **Evidence**:  
  - Step 3: Clicking **E (g1, value 0)** flipped **E**, **F (right)**, and **I (diagonally down-right)**.  
  - Step 5: Clicking **I (g1, value 1)** flipped only **I**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip the clicked cell, its right neighbor, and diagonally down-right neighbor (if in bounds).  
  - If value is 1: Flip only the clicked cell.  

---

#### **Glyph g2 Transition Rule**
- **When clicked cell is 0**: Flip the clicked cell, its **left neighbor**, and its **up neighbor** (if they exist).  
- **When clicked cell is 1**: **Unobserved** (no trajectory data).  
- **Evidence**:  
  - Step 1: Clicking **C (g2, value 0)** flipped **C** and **B (left)** (no up neighbor).  
  - Step 2: Clicking **H (g2, value 0)** flipped **H**, **G (left)**, and **E (up)**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip the clicked cell, its left neighbor, and up neighbor (if in bounds).  
  - If value is 1: **Unknown** (requires further observation).  

---

#### **Glyph g3 Transition Rule**
- **When clicked cell is 0**: Flip only the clicked cell.  
- **When clicked cell is 1**: **Unobserved** (no trajectory data).  
- **Evidence**:  
  - Step 4: Clicking **F (g3, value 0)** flipped only **F**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip only the clicked cell.  
  - If value is 1: **Unknown** (requires further observation).  

---

### **Unresolved Cases**
- **g2 and g3 when clicked cell is 1**: No trajectory data available to determine behavior.  
- **g1 when clicked cell is 1**: Only one example (step 5) confirms flipping the clicked cell, but no other scenarios were tested.  

**Note**: Rules apply independently of the goal and remaining clicks. Use the above transition rules for future tasks in this instance.
