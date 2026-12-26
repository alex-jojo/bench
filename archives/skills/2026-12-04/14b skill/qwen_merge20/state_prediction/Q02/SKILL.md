

# Synthesized Skill for Instance Q02

## Application Procedure

1. **Before each key press**, identify the two cards of the inspected color (B, G, or R) and determine their configuration:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **SPLIT**: One card in positions 1–3, one in 4–6.
   - **BOTH_RIGHT**: Both cards in positions 4–6.

2. **Apply the following rules** based on the inspected color and configuration:

---

## Key-Specific Rules

### **K1 (Blue - B)**
- **BOTH_LEFT**: Swap cards at **positions 2 and 5**.  
  *Evidence*: H01, H15, H19 (consistent across multiple trajectories).
- **SPLIT**: Move the **left B card to position 1** (front) and **swap the card at position 3 with the right B card**.  
  *Evidence*: H02 (step 3), H09 (step 2), H12 (step 2).
- **BOTH_RIGHT**: **Unresolved**. No consistent behavior observed (H02, H03, H04, H06, H18).

---

### **K2 (Green - G)**
- **BOTH_LEFT**: Move the **right G card to position 6** (end).  
  *Evidence*: H02 (step 1), H09 (step 4), H16 (step 1).
- **SPLIT**: Swap cards at **positions 3 and 6**.  
  *Evidence*: H01, H05, H12 (step 1), H15, H17, H19.
- **BOTH_RIGHT**: **Unresolved**. Only one trajectory (H04) suggests swapping positions 4 and 5, but this is unconfirmed (H04, H06).

---

### **K3 (Red - R)**
- **BOTH_LEFT**: Rotate the **first three positions left by two steps** (e.g., positions 1→2→3→1).  
  *Evidence*: H03 (step 1), H19 (step 4).
- **SPLIT**: Swap cards at **positions 4 and 5**.  
  *Evidence*: H01, H15, H19 (step 1), H17 (step 2).
- **BOTH_RIGHT**: **Unresolved**. H04 suggests swapping positions 1 and 4, but this is untested (H04, H18).

---

## Unresolved Cases

- **K1 (B)**:
  - Effects when B cards are in **BOTH_RIGHT** (H02, H03, H04, H06, H18).
- **K2 (G)**:
  - Effects when G cards are in **BOTH_RIGHT** (H04, H06, H12).
- **K3 (R)**:
  - Effects when R cards are in **BOTH_RIGHT** (H04, H18).
  - Effects when R cards are in **BOTH_LEFT** (H12, H18).

---

## Notes

- **Conflicts**: Some sources describe divergent actions for the same key/configuration (e.g., K1/SPLIT in H02 vs. H12). However, the most frequently observed actions (e.g., K2/SPLIT = swap 3↔6) are prioritized.
- **Unobserved Configurations**: Actions for untested cases (e.g., K1/BOTH_RIGHT) are unknown and may vary. Avoid assumptions; test empirically.
- **Terminal Reward**: Reaching the target state (e.g., cards in specific positions) earns a reward of 1. Exhausting the budget without success earns 0.

---

## Example Workflow

1. **Inspect K1 (B)**: If both B cards are in positions 2 and 3 (BOTH_LEFT), swap positions 2 and 5.
2. **Inspect K2 (G)**: If G cards are split (e.g., positions 2 and 5), swap positions 3 and 6.
3. **Inspect K3 (R)**: If R cards are split (e.g., positions 3 and 5), swap positions 4 and 5.

---

**Trajectory Evidence**: Rules are derived from H01–H20, with unresolved cases noted where observations are inconsistent or untested. Apply only confirmed rules for observed configurations.