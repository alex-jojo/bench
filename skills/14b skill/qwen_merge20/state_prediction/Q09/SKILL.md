

# Instance Q09: Card Rearrangement Skill

## Application Procedure
Before each key press, identify the positions of the two cards of the inspected color (R, B, or G). Based on their distribution across the queue (BOTH_LEFT, BOTH_RIGHT, or SPLIT), apply the corresponding rule. If no rule applies to the observed case, avoid assumptions and treat it as unresolved.

---

## Conditional Rules

### **K1 (Red - R)**
- **BOTH_LEFT (both reds in positions 1–3):**  
  Swap the **rightmost red card** with the **green card in position 6**.  
  *(Observed in H01, H15, H19)*

- **SPLIT (one red in positions 1–3, one in 4–6):**  
  - Swap the **left red card** with **position 1** and the **right red card** with **position 4**.  
    *(Observed in H01, H15, H20)*  
  - Alternatively, move the **right red card** to **position 1** and the **left red card** to **position 3**.  
    *(Observed in H01, H12)*  
  *(Note: Conflicting behaviors in SPLIT cases. Use the first rule unless evidence suggests otherwise.)*

- **BOTH_RIGHT (both reds in positions 4–6):**  
  - Swap the **rightmost red card** with the **first card (position 1)**.  
    *(Observed in H03, H14)*  
  - Or, move the **first card to the end** of the queue.  
    *(Observed in H03)*  
  *(Unresolved: No consistent rule for BOTH_RIGHT cases.)*

---

### **K2 (Blue - B)**
- **BOTH_LEFT (both blues in positions 1–3):**  
  - Move the **rightmost blue card** to **position 6**.  
    *(Observed in H02, H15, H19)*  
  - Or, swap **positions 2 and 3**.  
    *(Observed in H13)*  
  *(Unresolved: Inconsistent behavior in BOTH_LEFT cases.)*

- **SPLIT (one blue in positions 1–3, one in 4–6):**  
  - Move the **left blue card** to **position 5**.  
    *(Observed in H02, H14)*  
  - Or, swap **positions 1 and 5**.  
    *(Observed in H07, H17)*  
  *(Unresolved: Conflicting SPLIT behaviors.)*

- **BOTH_RIGHT (both blues in positions 4–6):**  
  - Rotate the **first three cards left once**.  
    *(Observed in H13)*  
  - Or, no visible change.  
    *(Observed in H08)*  
  *(Unresolved: No consistent rule for BOTH_RIGHT cases.)*

---

### **K3 (Green - G)**
- **BOTH_LEFT (both greens in positions 1–3):**  
  - Swap **positions 1 and 5**.  
    *(Observed in H03)*  
  - Or, shift both greens **right by one position**.  
    *(Observed in H08)*  
  *(Unresolved: Inconsistent BOTH_LEFT behavior.)*

- **SPLIT (one green in positions 1–3, one in 4–6):**  
  - Swap the **left green card** with **position 3** and the **right green card** with **position 6**.  
    *(Observed in H01, H15)*  
  - Or, move the **left green card** to **position 6** and the **right green card** to **position 3**.  
    *(Observed in H12, H17)*  
  - Or, swap **positions 2 and 4**.  
    *(Observed in H07)*  
  *(Unresolved: Multiple conflicting SPLIT behaviors.)*

- **BOTH_RIGHT (both greens in positions 4–6):**  
  - Swap **positions 2 and 4**.  
    *(Observed in H01, H13)*  
  - Or, move the **first green card** to **position 2**.  
    *(Observed in H15)*  
  *(Unresolved: Inconsistent BOTH_RIGHT behavior.)*

---

## Unresolved Cases
- **K1 (R):**  
  - Behavior when both reds are in the **right half** (BOTH_RIGHT).  
  - Behavior when reds are **split** (e.g., positions 2 and 5).  

- **K2 (B):**  
  - Behavior when both blues are in the **right half** (BOTH_RIGHT).  
  - Behavior when blues are **split** in configurations other than 1–3 and 4–6.  

- **K3 (G):**  
  - Behavior when greens are in the **left half** (BOTH_LEFT).  
  - Behavior when greens are in the **right half** (BOTH_RIGHT).  

- **General Conflicts:**  
  - Rules for SPLIT cases (K1, K2, K3) vary across sources. For example, K3’s SPLIT rule may involve swapping positions 3 and 6, 2 and 4, or moving cards to the end.  

---

## Notes
- **Trajectory Evidence:** Rules are based on observed transitions in H01–H20. Conflicting rules (e.g., K1’s SPLIT behavior) are noted as unresolved.  
- **Unconfirmed Scenarios:** Avoid applying rules to untested configurations (e.g., K2 with both blues in the right half).  
- **Failed Terminal Reward:** Some trajectories (e.g., H04, H11) ended with 0 reward, indicating untested configurations may not lead to the goal.  

Use this skill to guide decisions for new tasks, prioritizing tested rules and treating unresolved cases as unknown.