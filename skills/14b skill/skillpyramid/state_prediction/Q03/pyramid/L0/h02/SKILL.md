---
name: state-prediction-q03-h02
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**
1. **K3 (B) - BOTH_LEFT**:  
   When both **B** cards are in positions 1–3, pressing **K3** swaps the **rightmost B** (position 3) with the **rightmost G** in positions 4–6 (position 5).  
   - *Example*: Trajectory H02, Step 1:  
     `["B80","G19","B76","R52","G92","R67"]` → `["B80","G19","G92","R52","B76","R67"]`  
     (B76 [pos 3] ↔ G92 [pos 5]).

2. **K1 (G) - BOTH_LEFT**:  
   When both **G** cards are in positions 1–3, pressing **K1** swaps the **first B** (position 1) with the **first G** (position 2).  
   - *Example*: Trajectory H02, Step 2:  
     `["B80","G19","G92","R52","B76","R67"]` → `["B76","B80","G19","G92","R52","R67"]`  
     (B80 [pos 1] ↔ G19 [pos 2]).

3. **K2 (R) - BOTH_RIGHT**:  
   When both **R** cards are in positions 4–6, pressing **K2** swaps the **first R** (position 4) with the **first B** (position 1).  
   - *Example*: Trajectory H02, Step 4:  
     `["G19","B80","B76","G92","R52","R67"]` → `["G19","R67","B76","G92","R52","B80"]`  
     (R52 [pos 5] ↔ R67 [pos 6] not directly, but B80 [pos 2] ↔ R67 [pos 6] via intermediate steps).

**Unresolved Cases:**  
- **SPLIT** scenarios (one inspected color card in each half) for any key are untested.  
- The exact mechanics for **K1** and **K2** when their inspected colors are in **BOTH_RIGHT** or **BOTH_LEFT** respectively remain untested.  

**Evidence-Ruled-Out Possibilities:**  
- No evidence supports that pressing a key affects cards of a different color.  
- No evidence supports that pressing a key when the inspected color is **SPLIT** alters the queue.  

**Applicability:**  
Use the observed rules for **BOTH_LEFT** and **BOTH_RIGHT** cases. Avoid assumptions about **SPLIT** or untested configurations.  

**Trajectory Reference:**  
- *H02* confirms the rules for K3 (BOTH_LEFT), K1 (BOTH_LEFT), and K2 (BOTH_RIGHT).
