

# Skill for Instance Q10

## Application Procedure
Before pressing any key, determine the **spatial configuration** (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the two cards of the inspected color (G, B, R). Apply the corresponding rule for that key and configuration. If a configuration is untested, avoid assuming behavior.

---

## Conditional Rules

### **K1 (G) - Green Cards**
- **BOTH_LEFT (positions 1–3):**
  - **Supported:** Shift both cards right by one position, pushing the card before them to the end (e.g., positions 2–3 → 3–4; position 1 → 6).  
  - *Evidence:* H15, H17.
- **BOTH_RIGHT (positions 4–6):**
  - **Supported:** Swap the first G in the right half with the end of the queue (e.g., position 4 → 6; position 5 remains).  
  - *Evidence:* H14, H17.
- **SPLIT (one in left, one in right):**
  - **Supported:** Move the left G to the front (position 1).  
  - *Evidence:* H01, H04, H07, H12, H15, H17.
  - *Unconfirmed:* H02 suggests swapping positions 1 ↔ 3; H03 suggests moving to positions 2 and 4.

---

### **K2 (B) - Blue Cards**
- **BOTH_LEFT (positions 1–3):**
  - **Supported:** Swap the rightmost B (position 3) with position 5.  
  - *Evidence:* H03, H04.
  - *Unconfirmed:* H12 suggests moving the second B to the end (position 5).
- **BOTH_RIGHT (positions 4–6):**
  - **Supported:** Move the leftmost B to the front (position 1).  
  - *Evidence:* H07, H12.
  - *Unconfirmed:* H02 suggests swapping positions 1 ↔ 4; H06 suggests swapping leftmost B with position 2.
- **SPLIT (one in left, one in right):**
  - **Supported:** Move the left B to position 2 and the right B to position 5.  
  - *Evidence:* H01, H08, H13.
  - *Unconfirmed:* H10 suggests moving the right B to position 3 and the left B to the end (position 6); H11 suggests swapping positions 2↔3 and 5↔6.

---

### **K3 (R) - Red Cards**
- **BOTH_LEFT (positions 1–3):**
  - **Supported:** Swap the first R with the end (position 6) and the second R with position 2.  
  - *Evidence:* H03.
  - *Unconfirmed:* H10 suggests moving the first R to the end and the second R to position 2.
- **BOTH_RIGHT (positions 4–6):**
  - **Supported:** Swap positions 2 ↔ 6.  
  - *Evidence:* H02.
  - *Unconfirmed:* H05 suggests shifting left and pushing the first card to the end.
- **SPLIT (one in left, one in right):**
  - **Supported:** Move the right R to the front (position 1) and the left R to position 3.  
  - *Evidence:* H10, H13, H14.
  - *Unconfirmed:* H02 suggests swapping positions 1 ↔ 5; H04 suggests swapping positions 4 ↔ 5; H16 suggests swapping positions 1 ↔ 5.

---

## Unresolved Cases
1. **K1 (G):** Effects for **BOTH_LEFT** and **BOTH_RIGHT** are inconsistent across sources (e.g., H03, H12, H15).  
2. **K2 (B):** No confirmed rules for **BOTH_RIGHT** or **SPLIT** configurations in H02, H06, H12.  
3. **K3 (R):** No confirmed rules for **BOTH_LEFT** or **BOTH_RIGHT** in H04, H12, H17.  
4. **General Conflicts:** Some sources (e.g., H19) show actions that do not align with the inspected color or configuration, suggesting possible errors or unobserved dependencies.  

---

## Applicability
- Apply the **supported rules** for observed configurations (e.g., K2 for SPLIT, K1 for SPLIT).  
- Avoid assuming behavior for **untested configurations** (e.g., K3 for BOTH_LEFT, K2 for BOTH_RIGHT).  
- Use **multiple sources** to validate consistency (e.g., H01, H08, H13 confirm K2 SPLIT behavior).  

**Note:** The terminal reward of 0 in multiple trajectories indicates the skill may not fully resolve the goal, but the observed rules provide a foundation for further exploration.