

# Skill for Instance Q01

## **Application Procedure**
Before each key press (K1, K2, or K3), determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the inspected color's two cards. Apply the corresponding rule from the table below. If a branch is untested, avoid assumptions and treat it as unresolved.

---

## **Conditional Rules**

### **K1 (Red)**
| Branch       | Action                                                                 | Evidence                                                                 |
|--------------|------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **BOTH_LEFT** | Swap the two red cards.                                                | H01, H02, H06, H07, H10, H16, H20                                       |
| **SPLIT**     | Move the red card in the right half to the front.                      | H04, H06, H12, H17, H20                                                 |
| **BOTH_RIGHT**| Move the leftmost red card in the right half to the end.               | H05, H13, H18, H19                                                     |

---

### **K2 (Blue)**
| Branch       | Action                                                                 | Evidence                                                                 |
|--------------|------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **BOTH_LEFT** | Move the rightmost blue card in the left half to the end.              | H05, H07, H12, H13, H15, H18, H19                                      |
| **SPLIT**     | Swap the two blue cards.                                               | H01, H02, H03, H04, H06, H11, H12, H13, H14, H15, H16, H17, H18, H20  |
| **BOTH_RIGHT**| Move the leftmost blue card in the right half to the front.            | H01, H02, H03, H04, H10, H17, H20                                      |

---

### **K3 (Green)**
| Branch       | Action                                                                 | Evidence                                                                 |
|--------------|------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **BOTH_LEFT** | Move the leftmost green card in the left half to the end.              | H03, H05, H13, H16                                                     |
| **SPLIT**     | Move the green card in the right half to the end.                      | H02, H11, H13, H15, H18                                                |
| **BOTH_RIGHT**| Swap the two green cards.                                              | H01, H08, H10, H12, H17, H20                                           |

---

## **Unresolved Cases**
- **K1 (Red):**  
  - **BOTH_RIGHT** behavior is confirmed as moving the leftmost red to the end (H05, H13, H18, H19), but H15 suggests a rotation of positions 4–6. This may be an exception or misinterpretation.  
- **K2 (Blue):**  
  - **BOTH_LEFT** behavior is confirmed as moving the rightmost blue to the end (H05, H07, H12, H13, H15, H18, H19). H09's rule (move first green to end and last card to front) is untested and likely inapplicable.  
- **K3 (Green):**  
  - **SPLIT** behavior is mostly move to end (H02, H11, H13, H15, H18), but H04, H06, and H09 suggest alternative actions (move to pos4, swap with next card, or move first to end and last to front). These are untested.  
  - **BOTH_LEFT** and **BOTH_RIGHT** rules are supported but lack exceptions or edge cases.  

---

## **Cited Trajectories**
- Confirmed rules are supported by multiple trajectories (e.g., H01–H20).  
- Unresolved cases are marked as untested or based on single observations (e.g., H15's rotation for K1).  

---

**Note:** For untested branches, use the rules for observed cases and avoid assumptions. If a key press leaves the queue unchanged, it still costs one action.