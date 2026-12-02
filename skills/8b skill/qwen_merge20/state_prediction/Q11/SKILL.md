

# Skill: Color-Based Rearrangement Rules for Key Presses in Instance Q11

## Application Procedure
Before pressing a key, determine the **color distribution** of its assigned color (Red, Green, Blue) in the queue:
- **BOTH_LEFT**: Both cards in positions 1–3.
- **BOTH_RIGHT**: Both cards in positions 4–6.
- **SPLIT**: One card in each half.

Apply the corresponding rule for the key (K1: Red, K2: Green, K3: Blue) based on the observed behavior in the trajectory. If the color distribution changes during the process, re-evaluate the rule.

---

## Conditional Rules

### **K1 (Red)**
1. **BOTH_LEFT** → Move both Red cards to the **right half (positions 4–6)**, maintaining their original order.
   - *Example:* If Red cards are at positions 1 and 2, they move to positions 4 and 5.
2. **BOTH_RIGHT** → Move both Red cards to the **left half (positions 1–3)**, maintaining their original order.
   - *Example:* If Red cards are at positions 5 and 6, they move to positions 1 and 2.
3. **SPLIT** → Move the **left Red card to the right half** (positions 4–6), shifting it one position to the right. The right Red card remains in the right half.
   - *Example:* If Red cards are at positions 2 (left) and 5 (right), the left Red card moves to position 3.

---

### **K2 (Green)**
1. **BOTH_LEFT** → Move both Green cards to the **right half (positions 4–6)**, maintaining their original order.
   - *Example:* If Green cards are at positions 1 and 2, they move to positions 4 and 5.
2. **BOTH_RIGHT** → Move both Green cards to the **left half (positions 1–3)**, maintaining their original order.
   - *Example:* If Green cards are at positions 5 and 6, they move to positions 1 and 2.
3. **SPLIT** → **No effect** (observed in trajectory H16). If the Green cards are split, pressing K2 does not alter their positions.

---

### **K3 (Blue)**
1. **BOTH_LEFT** → Move both Blue cards to the **right half (positions 4–6)**, maintaining their original order.
   - *Example:* If Blue cards are at positions 1 and 2, they move to positions 4 and 5.
2. **BOTH_RIGHT** → Move both Blue cards to the **left half (positions 1–3)**, maintaining their original order.
   - *Example:* If Blue cards are at positions 5 and 6, they move to positions 1 and 2.
3. **SPLIT** → Move the **right Blue card to the left half**, placing it immediately before the left Blue card’s original position. The left Blue card remains in the left half.
   - *Example:* If Blue cards are at positions 3 (left) and 6 (right), the right Blue card moves to position 4 (left half).

---

## Unresolved Cases

### **K1 (Red)**
- **SPLIT**: Some sources suggest the left Red card moves to the front (H19), while others indicate a shift to the right half (H01, H02, H03, H05, H07, H09, H10, H11, H12, H13, H14, H15, H17). This inconsistency requires further testing to determine the exact behavior.

### **K2 (Green)**
- **SPLIT**: Trajectory H16 shows no effect, while other sources (H03, H05, H07, H09, H10, H11, H12, H13, H14, H15, H17) describe moving the right Green card to the left half. This discrepancy suggests the rule may depend on additional factors (e.g., card positions or other cards in the queue).

### **K3 (Blue)**
- **Split with non-adjacent positions**: Trajectory H16 suggests K3 swaps the first and fourth cards regardless of color, which may override the standard SPLIT rule. This behavior is untested for other configurations and requires validation.

---

## Notes
- **Consistency**: The rules assume the same key and case (e.g., K1 in SPLIT) use the same rearrangement rule across the trajectory.
- **Terminal Reward**: The terminal reward (1 or 0) confirms the rules' validity for the observed trajectory but does not guarantee generalization to all scenarios.
- **Edge Cases**: Unobserved scenarios (e.g., K1 in BOTH_RIGHT, K2 in SPLIT) may behave differently and require further testing.

---

## Citations
- **Trajectory H01–H20** provide evidence for the supported rules and unresolved cases.
- **Conflicting Evidence**: Steps in H16, H19, and H04 suggest alternative behaviors that may apply under specific conditions.