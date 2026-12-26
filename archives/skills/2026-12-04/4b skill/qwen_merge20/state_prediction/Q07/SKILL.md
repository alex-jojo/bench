

# Skill: Key-Color Card Rearrangement Based on Positional Halves

## Application Procedure

1. **Identify the two cards of the key's color** (B for K1, R for K2, G for K3) before each press.
2. **Determine the case** based on the positions of the two cards:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half (1–3 and 4–6).
3. **Apply the corresponding action** based on the case and key:
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards of the color.
   - **SPLIT**: Move the **right card to the left half** (positions 1–3), and the **left card to the right half** (positions 4–6), unless specified otherwise by the key's behavior.

---

## Conditional Rules

### **BOTH_LEFT/BOTH_RIGHT**
- **K1 (Blue)**: Swap the two blue cards. If both are in the left half (1–3), they may be moved to positions 2 and 4. If both are in the right half (4–6), they may be moved to positions 3 and 5.
- **K2 (Red)**: Swap the two red cards. If both are in the right half (4–6), they may be moved to positions 3 and 5.
- **K3 (Green)**: Swap the two green cards. If both are in the left half (1–3), they may be moved to positions 1 and 2. If both are in the right half (4–6), they may be moved to positions 4 and 5.

### **SPLIT**
- **K1 (Blue)**: Move the **right blue card to the left half** (e.g., position 4 → 3), and the **left blue card to the right half** (e.g., position 3 → 4).
- **K2 (Red)**: Move the **right red card to the left half** (e.g., position 6 → 3), and the **left red card to the right half** (e.g., position 3 → 4).
- **K3 (Green)**: Move the **right green card to the left half** (e.g., position 6 → 3), and the **left green card to the right half** (e.g., position 3 → 4).  
  - **Unresolved Case**: Some sources (e.g., H19, H20) suggest that K3 in SPLIT may not swap, but this is inconsistent with other sources (e.g., H06, H07).

---

## Resolved Cases

- **K1 (Blue)**:
  - **BOTH_LEFT**: Swapped to positions 2 and 4 (e.g., step 2 in H08).
  - **SPLIT**: Right card moved to left half (e.g., step 2 in H08).
- **K2 (Red)**:
  - **BOTH_RIGHT**: Swapped to positions 3 and 5 (e.g., step 4 in H08).
  - **SPLIT**: Right card moved to left half (e.g., step 3 in H08).
- **K3 (Green)**:
  - **BOTH_LEFT**: Swapped to positions 1 and 2 (e.g., step 1 in H08).
  - **SPLIT**: Right card moved to left half (e.g., step 1 in H08).

---

## Unresolved Cases

1. **K3 (Green) in SPLIT**:
   - Some sources (H19, H20) suggest no swap, while others (H06, H07) indicate the right card moves to the left. This discrepancy remains unresolved.
2. **BOTH_LEFT/BOTH_RIGHT for K3**:
   - Some sources (e.g., H08, H12) suggest moving cards to specific positions (1–2 or 4–5), while others (e.g., H10, H13) imply swapping. This rule is not fully consistent.
3. **K1 in BOTH_LEFT**:
   - Some sources (e.g., H08, H15) suggest moving cards to positions 2 and 4, while others (e.g., H10) imply swapping. This may depend on the key's color or the specific trajectory.

---

## Terminal Outcome

- **Reward 1**: Reaching the target state (e.g., specific card positions) ends the attempt with reward 1.
- **Reward 0**: Exhausting the budget without reaching the target results in reward 0. This may indicate the rules do not guarantee success in all cases.

---

## Notes

- **Key-Color Mapping**: K1 = Blue, K2 = Red, K3 = Green.
- **Action Cost**: Each press costs one action, even if the queue remains unchanged.
- **Queue Integrity**: The queue maintains six distinct cards, and the same key and case use the same rearrangement rule.