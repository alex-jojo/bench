---
name: state-prediction-p12-h08
description: |
  Transition Rules for Glyphs g1, g2, and g3 with Delegated Cell Flip
---

# Transition Rules for Glyphs g1, g2, and g3

## **g1: Flip Self When Clicked on 1**
- **Evidence**: In trajectory H08, clicking I (g1) when it was **1** flipped it to **0** (step 2). No other cells changed.
- **Application**: If a **g1** cell is **1** when clicked, [reuse skill: cell-value-flip | when: any click | provides: toggle cell value]. No neighbors are affected.
- **Unresolved**: Behavior when **g1** is clicked on **0** is untested.

## **g2: Flip Self and Up Neighbor When Clicked on 0**
- **Evidence**: In trajectory H08, clicking E (g2) when it was **0** flipped **E** to **1** and **B** (its up neighbor) to **1** (step 3). 
- **Application**: If a **g2** cell is **0** when clicked, [reuse skill: cell-value-flip | when: any click | provides: toggle cell value] and flip its **up neighbor** (if within bounds).
- **Unresolved**: Behavior when **g2** is clicked on **1** is untested.

## **g3: Flip Self When Clicked on 1**
- **Evidence**: In trajectory H08, clicking H (g3) when it was **1** flipped it to **0** (step 1), and clicking G (g3) when it was **1** flipped it to **0** (step 4). No other cells changed.
- **Application**: If a **g3** cell is **1** when clicked, [reuse skill: cell-value-flip | when: any click | provides: toggle cell value]. No neighbors are affected.
- **Unresolved**: Behavior when **g3** is clicked on **0** is untested.

---

### **Notes on Rule Application**
- **Original State**: All changes are computed using the original board state before the click.
- **Boundaries**: Neighbor updates are clipped at the board edges (e.g., no up neighbor for row 1, no down neighbor for row 3).
- **Simultaneity**: All updates occur at once; intermediate changes do not trigger chained reactions.

### **Unresolved Cases**
- **g1** clicked on **0**
- **g2** clicked on **1**
- **g3** clicked on **0**

These scenarios are not covered by the provided evidence and require further testing to confirm rules.
