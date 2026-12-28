---
name: state-prediction-p08-h19
description: |
  Skill Output
---

### Skill Output

#### **Glyph g3**  
[reuse skill: cell-flip-atomic | when: clicking a g3 cell | provides: flips the clicked cell's value (0↔1) without neighbor effects]

#### **Glyph g2**  
[reuse skill: cell-flip-atomic | when: clicking a g2 cell | provides: flips the clicked cell's value (0↔1) without neighbor effects]

#### **Glyph g1**  
[reuse skill: cell-flip-atomic | when: clicking a g1 cell | provides: flips the clicked cell's value (0↔1) without neighbor effects]

#### **Supporting Evidence**  
- Trajectory H19: Clicking **F (g3)** changed its value from **1 → 0** (flipped).  
- Clicking **A (g3)** changed its value from **0 → 1** (flipped).  
- Clicking **C (g2)** changed its value from **1 → 0** (flipped).  
- No neighbors of F, A, or C were modified in these steps.  

#### **Application Procedure**  
1. **For g3, g2, and g1:**  
   - [reuse skill: cell-flip-atomic | when: any glyph is clicked | provides: flips the clicked cell's value (0↔1) without neighbor effects]  
   - Example: Clicking **F (g3)** changes F from 1 → 0.  

2. **For g1:**  
   - [reuse skill: cell-flip-atomic | when: any glyph is clicked | provides: flips the clicked cell's value (0↔1) without neighbor effects]  
   - **Note:** This operation is assumed to apply to g1 cells based on the problem's structure, though no explicit examples are provided in the trajectory.  

**Unresolved Cases:**  
- The rules for **g1** are **not determined** from the given trajectory.  
- The behavior of g1 cells (e.g., neighbors) remains **unverified**.  

**Terminal Reward:**  
- A recorded attempt earns **1** if the final state matches the goal (000111110), otherwise **0**.  
- The terminal reward in the trajectory is **0**, indicating the goal was not achieved.  

**Note:** The rules for g3 and g2 are supported by the provided trajectory. For g1, further observations are required to infer its behavior.
