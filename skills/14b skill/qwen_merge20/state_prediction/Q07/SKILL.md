

# Skill for Instance Q07: Card Queue Rearrangement

---

## **Application Procedure**

Before each key press:
1. **Identify the inspected color** (K1: Blue, K2: Red, K3: Green) and the **positions of its two cards** in the queue.
2. Determine the **case**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. Apply the corresponding rule for the key and case (see **Conditional Rules** below).
4. If the case is **unresolved** (no consistent rule), avoid pressing the key unless further evidence is available.

---

## **Conditional Rules**

### **K2 (Red)**
- **BOTH_LEFT**: Swap **positions 1 ↔ 5**.  
  *Evidence*: H01 (step 6), H02 (step 1), H03 (step 3), H11 (step 3), H16 (step 2).
- **BOTH_RIGHT**: Swap **positions 5 ↔ 6**.  
  *Evidence*: H01 (step 3), H04 (step 1), H12 (step 4), H18 (step 4).
- **SPLIT**: Swap **positions 1 ↔ 5** (if one red in left, one in right).  
  *Evidence*: H02 (step 1), H04 (step 4), H12 (step 3), H20 (step 4).  
  *Conflict*: H14 (step 5) suggests different movement for SPLIT (R16 to 2, R19 to 5).  
  *Unresolved*: K2’s behavior for SPLIT may depend on specific card positions (e.g., proximity to halves).

---

### **K3 (Green)**
- **SPLIT**: Swap **positions 3 ↔ 6**.  
  *Evidence*: H01 (step 2), H02 (steps 2, 6), H03 (step 2), H12 (step 3), H19 (step 1), H20 (step 3).
- **BOTH_RIGHT**: Leave the queue **unchanged**.  
  *Evidence*: H01 (steps 7, 8), H13 (step 1), H14 (step 4), H18 (step 4).  
  *Conflict*: H19 (step 5) suggests rotating positions 4–6 left by one.  
  *Unresolved*: K3’s behavior for **BOTH_LEFT** (both in 1–3) is untested.

---

### **K1 (Blue)**
- **BOTH_LEFT**: Swap **positions 1 ↔ 4**.  
  *Evidence*: H01 (step 1), H14 (step 7), H15 (step 3), H17 (step 5), H20 (step 2).  
  *Conflict*: H08 (step 2) swaps 2 ↔ 3; H12 (step 1) swaps left half with right half.  
- **BOTH_RIGHT**: Swap **positions 2 ↔ 4**.  
  *Evidence*: H08 (step 2), H11 (step 1), H17 (step 1), H18 (step 3).  
  *Conflict*: H14 (step 4) swaps 3 ↔ 4 and 5 ↔ 6 for SPLIT.  
- **SPLIT**: Move the **right blue card to position 5** (middle-right).  
  *Evidence*: H16 (steps 1, 4), H17 (step 4).  
  *Unresolved*: K1’s behavior for **BOTH_LEFT** and **BOTH_RIGHT** is inconsistent across sources. No evidence for SPLIT beyond specific positions.

---

## **Unresolved Cases**

- **K1 (Blue):**
  - **BOTH_LEFT**: Inconsistent rules (swap 1↔4, 2↔3, or left half with right half).
  - **BOTH_RIGHT**: Inconsistent rules (swap 2↔4, or other positions).
  - **SPLIT**: Limited to specific positions (e.g., 1 and 4). Generalization uncertain.

- **K2 (Red):**
  - **SPLIT**: Conflicting outcomes (swap 1↔5 vs. move cards to 2 and 5).
  - **BOTH_LEFT/BOTH_RIGHT**: Only tested for specific configurations (e.g., non-adjacent cards).

- **K3 (Green):**
  - **BOTH_LEFT**: No observed behavior.
  - **BOTH_RIGHT**: Conflicting rules (unchanged vs. rotate 4–6 left).

---

## **Application Notes**

- **Use Supported Rules**: Apply the confirmed rules for K2 (BOTH_LEFT, BOTH_RIGHT, SPLIT), K3 (SPLIT, BOTH_RIGHT), and K1 (limited cases).
- **Avoid Assumptions**: Do not infer rules for unresolved cases (e.g., K1 with BOTH_LEFT/BOTH_RIGHT, K2 with SPLIT, K3 with BOTH_LEFT).
- **Test Unresolved Cases**: Prioritize testing K1’s behavior in SPLIT and BOTH_LEFT/BOTH_RIGHT scenarios, and K3’s actions for BOTH_LEFT.

---

**Citations**: Rules derived from trajectories H01–H20, with evidence cited in **Conditional Rules** and **Unresolved Cases** sections.