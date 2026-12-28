---
name: state-prediction-p05-h05
description: |
  Skill for instance P05 with state transition rules for glyphs g2 and g3, delegating to shared rules.
---

# Skill for Instance P05

## Supported Rules

### g2
- **When clicked and the cell is 0**: Flips to 1, and the **left neighbor** flips.
- **When clicked and the cell is 1**: Flips to 0, and **no neighbors** are affected.

**Evidence**:  
- Clicking **C (g2, 0)** in the initial state (000101101) caused **C to flip to 1** and **B (left neighbor) to flip to 1**.  
- Clicking **C (g2, 1)** in the fourth step (001000101) caused **C to flip to 0** with **no changes to neighbors**.  
- Clicking **A (g2, 0)** in the fifth step (000000101) caused **A to flip to 1** with **no changes to neighbors** (since A is on the leftmost column).

### g3
- **When clicked and the cell is 1**: Flips to 0, and the **right neighbor** flips if it was 0.

**Evidence**:  
- Clicking **D (g3, 1)** in the second step (001101101) caused **D to flip to 0** and **E (right neighbor) to flip to 1**.  
- Clicking **E (g3, 1)** in the third step (001011101) caused **E to flip to 0** with **no changes to neighbors** (since the right neighbor, F, was 1).  

### g1
- **No evidence** in the recorded attempts to determine the rules.  
- The trajectory does not include any clicks on g1 (buttons B, F, H). Thus, the behavior of g1 remains untested and cannot be inferred from the given data.

## Application Procedure

1. **For g2**:  
   [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g2 | provides: state transition rules for g2]  
   - If the clicked cell is 0, flip it to 1 and toggle the left neighbor.  
   - If the clicked cell is 1, flip it to 0 and leave neighbors unchanged.  
   - **Boundary cases**: If the cell is on the leftmost column, no left neighbor exists, so only the clicked cell is flipped.

2. **For g3**:  
   [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g3 | provides: state transition rules for g3]  
   - If the clicked cell is 1, flip it to 0 and toggle the right neighbor if it was 0.  
   - If the clicked cell is 0, no rule is defined (no evidence in the trajectory).

3. **For g1**:  
   - No rules can be determined from the provided trajectory. Further observations are required to infer the behavior of g1.

## Unresolved Cases
- The rules for **g1** are not supported by the recorded attempts.  
- The behavior of g3 when the clicked cell is 0 is untested and cannot be inferred.  
- The rules for g1 may require additional data to be fully determined.
