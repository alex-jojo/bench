

# Skill for Instance Q02

## Supported Rules

### **K1 (B - Blue)**
- **BOTH_LEFT**: Swap positions **2 ↔ 5**.  
  *Observed in H01, H19, H12 (step 5).*
- **SPLIT**: Multiple observed actions:
  - Swap positions **3 ↔ 4** (H02, H18).
  - Swap positions **1 ↔ 4** and **2 ↔ 3** (H12, H14).
  - Move left B to **position 1**, right B to **position 2** (H05).
  - *Note:* Rules vary by source; prioritize observed consistency.
- **BOTH_RIGHT**: No consistent rule across sources (H04, H14, H18 show different behaviors).

### **K2 (G - Green)**
- **SPLIT**: Swap positions **3 ↔ 6**.  
  *Observed in H01, H02, H05, H08, H09, H12, H15, H18, H19.*
- **BOTH_LEFT**: Observed actions vary:
  - No effect (H07).
  - Swap positions **2 ↔ 6** (H13).
  - Move the second G to the end (H03).
  - Move G to front (H16, H20).
- **BOTH_RIGHT**: Observed actions vary:
  - Move left G to front (H14, H18).
  - Swap positions **1 ↔ 5**, **2 ↔ 3** (H12).

### **K3 (R - Red)**
- **SPLIT**: Multiple observed actions:
  - Swap positions **4 ↔ 5** (H02).
  - Move right R to **position 6** (H09, H13, H16).
  - Rotate positions **4 → 5 → 6** clockwise (H01).
  - Swap positions **4 ↔ 6** (H12).
  - Move left R to **position 1** (H17).
  - Swap positions **1 ↔ 4** (H07, H08, H10, H18, H19).
- **BOTH_LEFT**: Observed actions vary:
  - Rotate first three positions **left** (H03, H05, H11, H18, H19).
  - Swap positions **1 ↔ 2** (H14).
- **BOTH_RIGHT**: Observed actions vary:
  - Swap positions **1 ↔ 4** (H07, H08, H10, H18, H19).
  - Move left R to front (H14, H18).

---

## Unresolved Cases

- **K1 (B):**  
  - **SPLIT**: No universally consistent rule (H02, H12, H14, H05 show conflicting actions).  
  - **BOTH_RIGHT**: No consistent rule (H04, H14, H18 show different behaviors).
- **K2 (G):**  
  - **BOTH_LEFT**: No single rule (H07, H13, H03, H16, H20 show variation).  
  - **BOTH_RIGHT**: No single rule (H12, H14, H18 show variation).
- **K3 (R):**  
  - **SPLIT**: Multiple conflicting rules (H02, H09, H13, H16, H12, H17, H07, H08, H10, H18, H19).  
  - **BOTH_LEFT**: No single rule (H03, H05, H11, H18, H19, H14).  
  - **BOTH_RIGHT**: No single rule (H07, H08, H10, H18, H19, H14).

---

## Applicability

- **Apply supported rules** for the observed branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on the inspected color's card positions.
- **For untested or conflicting branches**, treat as unknown and avoid applying rules without further validation.
- **Prioritize observed consistency** for SPLIT actions (e.g., K2 SPLIT swaps 3 ↔ 6, K1 SPLIT swaps 3 ↔ 4 in H02).

---

## Application Procedure

1. **Determine the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color (B, G, or R) based on card positions.
2. **Apply the supported rule** for the key and branch:
   - **K1 (B):** Use `BOTH_LEFT` (swap 2 ↔ 5) if confirmed. For SPLIT, use the most frequently observed rule (e.g., swap 3 ↔ 4).
   - **K2 (G):** Use `SPLIT` (swap 3 ↔ 6) if confirmed. For other branches, note uncertainty.
   - **K3 (R):** Use `SPLIT` (e.g., move right R to 6) if confirmed. For other branches, note uncertainty.
3. **For unresolved cases**, avoid applying rules and consider the action as potentially risky or unknown.

---

## Notes

- **Conflicts**: Rules for the same key/branch vary across sources (e.g., K1 SPLIT, K3 SPLIT). Use the most frequently observed rule or flag for further testing.
- **Unobserved cases**: K1 BOTH_RIGHT, K2 BOTH_LEFT/BOTH_RIGHT, and K3 BOTH_LEFT/BOTH_RIGHT require additional data to resolve.
- **Terminal Reward**: Confirmed rules (e.g., K2 SPLIT, K1 BOTH_LEFT) contributed to successful goal attainment in some trajectories (H01, H18).

---

**Trajectory Evidence:**  
- H01, H12, H18, H19 confirm key rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT/BOTH_LEFT).  
- Unresolved cases remain untested or require further validation.