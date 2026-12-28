---
name: state-prediction-p03-h16
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

**g2:**  
- [reuse skill: cell-value-flip | when: clicked on g2 | provides: value flip]  
- **Evidence:** Clicking C (g2, 0) flips to 1; clicking G (g3, 1) flips to 0.  

**g3:**  
- [reuse skill: cell-value-flip | when: clicked on g3 | provides: value flip]  
- **Evidence:** Clicking G (g3, 1) flips to 0; clicking E (g3, 1) flips to 0; clicking D (g3, 0) flips to 1.  

**g1:**  
- **No observed data.**  
  **Unresolved:** No clicks on g1 in the trajectory. The rule for g1 cannot be determined from the given evidence.  

---

**Application Procedure:**  
1. [reuse skill: cell-value-flip | when: g2/g3 clicked | provides: value toggle]  
   - Clicking a cell of glyph g2 or g3 toggles its state (0 ↔ 1).  
   - No neighbors are affected.  
   - Example: Clicking a g2 cell with state 0 changes it to 1.  

2. **For g1:**  
   - **Unverified:** No data exists to infer rules for g1.  
   - **Hypothesis:** If g1 were clicked, it might behave like g2/g3 (flip), but this is untested.  

**Unresolved Cases:**  
- The rule for g1 remains unknown due to lack of observed clicks.  
- The environment may have different rules for g1, but the provided trajectory does not include such examples.  

**Trajectory ID:** H16  
**Key Observations:**  
- All clicks on g2/g3 resulted in the clicked cell flipping, with no neighbor changes.  
- No data on g1 to infer its behavior.
