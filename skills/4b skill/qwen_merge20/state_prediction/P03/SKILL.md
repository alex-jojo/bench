

# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **When clicked is 0**:  
  - The cell **flips** (0 → 1).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (0, 0) → 0  
    - (0, 1) → 1  
- **When clicked is 1**:  
  - The cell **flips** (1 → 0).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (1, 0) → 1  
    - (1, 1) → 0  

### **g2**
- **When clicked is 0**:  
  - The cell **flips** (0 → 1).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (0, 0) → 0  
    - (0, 1) → 1  
- **When clicked is 1**:  
  - The cell **flips** (1 → 0).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (1, 0) → 1  
    - (1, 1) → 1  

### **g3**
- **When clicked is 0**:  
  - The cell **flips** (0 → 1).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (0, 0) → 0  
    - (0, 1) → 1  
- **When clicked is 1**:  
  - The cell **flips** (1 → 0).  
  - **Neighbors** are updated based on the neighbor_table:  
    - (1, 0) → 0  
    - (1, 1) → 1  

---

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Flip the cell** (0 → 1 or 1 → 0).  
4. **For each neighbor**, determine the (clicked, neighbor) pair and apply the corresponding neighbor_table for the glyph.  
5. **Apply changes simultaneously** using the original board state before the click.  
6. **Clip at boundaries** (e.g., no right/down neighbors at edges).  

---

## Neighbor Table Definitions

| Glyph | (clicked, neighbor) | Neighbor Value |
|-------|---------------------|----------------|
| **g1** | (0, 0)              | 0              |
|       | (0, 1)              | 1              |
|       | (1, 0)              | 1              |
|       | (1, 1)              | 0              |
| **g2** | (0, 0)              | 0              |
|       | (0, 1)              | 1              |
|       | (1, 0)              | 1              |
|       | (1, 1)              | 1              |
| **g3** | (0, 0)              | 0              |
|       | (0, 1)              | 1              |
|       | (1, 0)              | 0              |
|       | (1, 1)              | 1              |

---

## Unresolved Cases

- **Boundary effects**: The rules assume that neighbors exist unless the cell is at an edge. For example, clicking a corner cell (e.g., A) has no left or up neighbors, so those are not updated.  
- **Glyph-specific variations**: While the neighbor tables are defined for all glyphs, the exact stencil (e.g., right, down, left, up) may vary based on the cell's position.  
- **Unobserved scenarios**: The neighbor tables are based on the provided trajectory, and no evidence exists for all possible (clicked, neighbor) pairs in edge cases (e.g., corner cells).  

---

## Terminal Reward

- A terminal reward of **1** is given if the final board matches the goal (e.g., "001000011"). Otherwise, the reward is **0**.  
- The rules apply independently of the goal or remaining clicks.  

This skill synthesizes the most consistent rules from the provided sources, prioritizing the detailed neighbor tables from H17 and resolving conflicts by aligning with the observed trajectory.