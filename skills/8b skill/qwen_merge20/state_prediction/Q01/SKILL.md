

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q01

## Application Procedure
Before each press, determine the positions of the two cards of the inspected color (R, B, G) in the queue. Classify their positions as **BOTH_LEFT** (1–3), **SPLIT** (one in 1–3, one in 4–6), or **BOTH_RIGHT** (4–6). Apply the corresponding rule based on the key and case. If a rule is not explicitly defined for a case, consult the **Unresolved Cases** section.

---

## Conditional Rules

### **K1 (Red - R)**
- **BOTH_LEFT (1–3):**  
  - **Swap** the two R cards.  
    *Example:* In step 2, R44 (pos 1) and R61 (pos 2) were swapped to [R61, R44, ...].  
    *Source:* H01, H02, H06, H12, H16.

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Move the rightmost R card to the front**.  
    *Example:* In step 2, R96 (pos 6) was moved to front.  
    *Source:* H02, H06, H10, H11, H15, H16, H20.  
  - *Conflict:* Some sources (H01, H12, H14, H17, H18) suggest swapping instead.  

- **BOTH_RIGHT (4–6):**  
  - **Move the leftmost R card to the front** (H02, H06, H12, H13, H15, H16, H18).  
  - *Conflict:* Some sources (H01, H05, H07, H09, H13) suggest swapping or moving the rightmost R to the end.  

---

### **K2 (Blue - B)**
- **BOTH_LEFT (1–3):**  
  - **Move the rightmost B card to the end**.  
    *Example:* In step 3, B58 (pos 2) was moved to end.  
    *Source:* H02, H05, H10, H15, H16, H19.  

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Swap the two B cards**.  
    *Example:* In step 2, B79 (pos 3) and B12 (pos 6) were swapped.  
    *Source:* H01, H02, H06, H10, H12, H13, H14, H17, H18.  

- **BOTH_RIGHT (4–6):**  
  - **Move the leftmost B card to the front**.  
    *Example:* In step 3, B79 (pos 4) was moved to front.  
    *Source:* H01, H02, H06, H12, H13, H15, H16, H18.  

---

### **K3 (Green - G)**
- **BOTH_LEFT (1–3):**  
  - **Move the leftmost G card to the end**.  
    *Example:* In step 1, G67 (pos 1) was moved to end.  
    *Source:* H02, H10, H15, H19.  

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Move the rightmost G card to the end**.  
    *Example:* In step 2, G65 (pos 4) was moved to end.  
    *Source:* H05, H06, H09, H10, H12, H13, H15, H19.  
  - *Conflict:* Some sources (H01, H03, H06, H12, H16, H17, H18) suggest swapping instead.  

- **BOTH_RIGHT (4–6):**  
  - **Swap the two G cards**.  
    *Example:* In step 4, G3 (pos 4) and G6 (pos 5) were swapped.  
    *Source:* H01, H03, H06, H12, H16, H17, H18.  

---

## Unresolved Cases
- **K1 (R) SPLIT:** Conflicting rules (swap vs. move rightmost to front).  
- **K1 (R) BOTH_RIGHT:** Conflicting rules (move leftmost to front vs. swap).  
- **K3 (G) SPLIT:** Conflicting rules (move rightmost to end vs. swap).  
- **K2 (B) BOTH_LEFT:** No evidence for alternative rules.  
- **K3 (G) BOTH_LEFT:** No evidence for alternative rules.  

---

## Observations
- Rules are derived from observed transitions in trajectories (H01–H20).  
- **K1 (R) SPLIT** and **K3 (G) SPLIT** have inconsistent behavior across sources.  
- **K2 (B) BOTH_LEFT** and **K3 (G) BOTH_LEFT** lack explicit evidence.  
- **K1 (R) BOTH_RIGHT** and **K3 (G) BOTH_RIGHT** have conflicting rules.  

---

## Notes
- A single example does not establish a universal rule.  
- Rules apply only to cases explicitly tested in the trajectories.  
- Untested scenarios (e.g., **BOTH_LEFT** for K1 or K3) may behave differently.  

This skill enables applying the observed rules to new states while acknowledging limitations in untested configurations.