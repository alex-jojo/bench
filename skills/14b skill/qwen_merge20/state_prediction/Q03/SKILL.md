

# Skill for Instance Q03: Card Queue Rearrangement Rules

## Application Procedure

1. **Identify the inspected color** based on the key pressed (K1 = Green, K2 = Red, K3 = Blue).
2. **Determine the branch** (BOTH_LEFT, SPLIT, or BOTH_RIGHT) by checking the positions of the two cards of the inspected color:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **SPLIT**: One card in positions 1–3, one in 4–6
   - **BOTH_RIGHT**: Both cards in positions 4–6
3. **Apply the confirmed rule** for the key and branch (see Conditional Rules below).
4. **Avoid assumptions** for unresolved cases (see Unresolved Cases below).

---

## Conditional Rules

### **K1 (Green)**
| Branch       | Action                                | Evidence Sources           |
|--------------|---------------------------------------|----------------------------|
| **BOTH_LEFT** | Swap positions **1 ↔ 5**              | H01, H07, H08              |
| **SPLIT**     | Swap positions **1 ↔ 3**              | H01, H02, H05, H06, H08, H11, H12, H16, H20 |
| **BOTH_RIGHT** | **Unconfirmed** (no data)             | All sources                |

---

### **K2 (Red)**
| Branch       | Action                                | Evidence Sources           |
|--------------|---------------------------------------|----------------------------|
| **BOTH_LEFT** | Swap positions **1 ↔ 6**              | H01, H07, H08              |
| **BOTH_RIGHT** | Swap positions **2 ↔ 6**              | H01, H02, H07, H14, H16, H20 |
| **SPLIT**     | **Unconfirmed** (conflicting data)    | H01 (swap 1 ↔ 3), H11 (swap 1 ↔ 3), H15 (rotate 1 → 2 → 3), H16 (swap 3 ↔ 1) |

---

### **K3 (Blue)**
| Branch       | Action                                | Evidence Sources           |
|--------------|---------------------------------------|----------------------------|
| **BOTH_LEFT** | Swap positions **3 ↔ 5**              | H01, H02, H03, H08, H11, H17, H19 |
| **SPLIT**     | **Unconfirmed** (conflicting data)    | H01 (no change), H05 (move left B to end), H11 (rotate queue), H12 (swap 2 ↔ 4), H16 (swap 2 ↔ 3), H17 (move B left or to 6), H19 (move B to 2 and 4) |
| **BOTH_RIGHT** | Swap positions **2 ↔ 4**              | H07, H14, H16, H20         |

---

## Unresolved Cases

### **K1 (Green)**
- **BOTH_RIGHT**: No observed behavior (all sources silent).
- **SPLIT**: Conflicting evidence (e.g., H04: reverse first 3, H05: swap 1 ↔ 3, H19: reverse first 3).

### **K2 (Red)**
- **SPLIT**: Conflicting evidence (H01: swap 1 ↔ 3, H11: swap 1 ↔ 3, H15: rotate 1 → 2 → 3, H16: swap 3 ↔ 1).
- **BOTH_LEFT**: Confirmed in some sources (H01, H07), but H05 shows no clear rule.

### **K3 (Blue)**
- **SPLIT**: Conflicting evidence (H01: no change, H05: move left B to end, H11: rotate queue, H12: swap 2 ↔ 4, H16: swap 2 ↔ 3, H17: move B left or to 6, H19: move B to 2 and 4).
- **BOTH_RIGHT**: Confirmed in some sources (H07, H14, H16, H20), but H03 and H09 show no data.

---

## Notes on Conflicts and Uncertainties

- **K1 (Green) SPLIT**: Multiple sources describe different actions (swap 1 ↔ 3, reverse first 3). The most frequently observed rule is **swap 1 ↔ 3**, but this remains uncertain due to conflicting evidence.
- **K2 (Red) SPLIT**: No consistent rule exists. Some sources suggest **swap 1 ↔ 3**, others **rotate 1 → 2 → 3**, and others show **swap 3 ↔ 1**. This branch requires further testing.
- **K3 (Blue) SPLIT**: No single rule applies. Actions include **no change**, **rotate queue**, **swap 2 ↔ 4**, **move B to 2 and 4**, and **move B left or to 6**. This is a high-priority unresolved case.

---

## Final Guidance

- **Apply confirmed rules** for K1 (BOTH_LEFT), K2 (BOTH_LEFT and BOTH_RIGHT), and K3 (BOTH_LEFT and BOTH_RIGHT) as listed.
- **Avoid assumptions** for unresolved cases (e.g., K1/BOTH_RIGHT, K2/SPLIT, K3/SPLIT).
- **Test unresolved cases** in future steps to confirm their behavior.