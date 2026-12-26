

# Synthesized Skill for Instance Q05

## Application Procedure
1. **Identify the inspected color** (B, R, G) based on the key pressed (K1, K2, K3).
2. **Locate both cards of the inspected color** in the queue.
3. **Determine their configuration**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
4. **Apply the corresponding rule** for the key and configuration (see Conditional Rules).
5. **If the configuration is untested**, avoid assuming a rule unless forced by the queue state.

---

## Conditional Rules

### **K1 (B Inspection)**
- **BOTH_RIGHT**:
  - Move the **leftmost B in positions 4–6 to position 1** (H01, H04, H09, H11, H12, H18).
- **SPLIT**:
  - **Option 1**: Move the **left B (positions 1–3) to position 6**, and the **right B (positions 4–6) to position 4** (H01).
  - **Option 2**: Swap the **left B with the right B** (e.g., positions 1 and 6) (H04).
  - **Option 3**: Perform a **left rotation** of the entire queue (H03).
  - **Option 4**: Swap the **left B to position 2** and the **right B to position 4** (H17).
- **BOTH_LEFT**:
  - **Unresolved**: No consistent rule observed (H05, H19).

### **K2 (R Inspection)**
- **BOTH_RIGHT**:
  - Move the **leftmost R in positions 4–6 to position 2** (H01, H10).
  - **Alternative**: Swap **positions 2 and 4** (H12).
- **SPLIT**:
  - **Option 1**: Swap the **two R cards** (e.g., positions 2 and 5) (H04, H16, H20).
  - **Option 2**: Swap the **R cards to positions 2 and 5** (H19).
- **BOTH_LEFT**:
  - **Unresolved**: No consistent rule observed (H05, H19).

### **K3 (G Inspection)**
- **BOTH_RIGHT**:
  - Move the **leftmost G in positions 4–6 to position 1** (H01, H04, H09, H12, H18).
  - **Alternative**: Swap **positions 1 and 4** (H02, H06).
- **SPLIT**:
  - **Option 1**: Swap the **two G cards** (e.g., positions 3 and 5) (H02, H12, H13).
  - **Option 2**: Move the **left G to position 1** and the **right G to position 4** (H04).
  - **Option 3**: Move the **left G to position 1** and the **right G to position 3** (H15).
- **BOTH_LEFT**:
  - Move the **rightmost G in positions 1–3 to position 6** (H01).
  - **Alternative**: Swap **positions 1 and 2** (H15).

---

## Unresolved Cases
- **K1 (B)**:
  - **BOTH_LEFT**: No observed behavior (H05, H19).
  - **SPLIT**: Multiple conflicting rules (H01, H04, H03, H17).
- **K2 (R)**:
  - **BOTH_LEFT**: No observed behavior (H05, H19).
  - **SPLIT**: Inconsistent swaps (H04, H16, H20).
- **K3 (G)**:
  - **BOTH_LEFT**: Uncertain behavior (H15 vs. H01).
  - **BOTH_RIGHT**: Some sources suggest swapping with position 1 (H01, H04), others with position 4 (H02, H06).
  - **SPLIT**: Multiple swap patterns (H02, H12, H13, H15).

---

## Evidence
- **Consistent Rules**:
  - K1 (BOTH_RIGHT) and K3 (BOTH_RIGHT) are confirmed across multiple trajectories (H01, H04, H09, H18).
  - K2 (SPLIT) swaps R cards in H04, H16, and H20.
- **Conflicting Rules**:
  - K1 (SPLIT) has 4 distinct behaviors (H01, H03, H04, H17).
  - K3 (SPLIT) has 3 distinct behaviors (H02, H12, H15).
- **Unobserved Cases**:
  - K1 (BOTH_LEFT), K2 (BOTH_LEFT), K3 (BOTH_LEFT) are untested in most sources.
  - K2 (BOTH_RIGHT) and K3 (BOTH_RIGHT) have partial evidence.

---

## Notes
- Use **only the rules explicitly confirmed** by the provided sources.
- **Avoid untested configurations** unless forced by the queue state.
- Conflicting rules for SPLIT cases may reflect different sub-conditions (e.g., specific card positions or interactions). Further testing is required to resolve ambiguities.