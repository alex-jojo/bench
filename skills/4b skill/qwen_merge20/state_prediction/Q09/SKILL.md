

# Q09 Key Rearrangement Skill

## Application Procedure

1. **Identify the color of the key** (K1: Red, K2: Blue, K3: Green).
2. **Determine the branch** (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the color.
3. **Apply the corresponding rule** for the key and branch.
4. **Execute the rearrangement** as described in the rules, ensuring the queue is updated accordingly.
5. **Check for the goal state** after each press. If reached, the attempt ends with reward 1. If not, continue until budget is exhausted.

---

## Conditional Rules

### **K1 (Red)**
- **BOTH_LEFT**: Swap the two Red cards with the cards in the right half (positions 4–6).
- **BOTH_RIGHT**: Swap the two Red cards with the cards in the left half (positions 1–3).
- **SPLIT**: Move the left Red card to the right half (positions 4–6), and the right Red card remains in the right half.

**Supporting Evidence**:  
- Confirmed in H01, H03, H06, H10, H13, H17, H18, H19.

---

### **K2 (Blue)**
- **BOTH_RIGHT**: Do nothing (no change to the queue).
- **SPLIT**: Move the left Blue card to the right half (positions 4–6), and the right Blue card remains in the right half.
- **BOTH_LEFT**: Swap the two Blue cards with the cards in the right half (positions 4–6).

**Supporting Evidence**:  
- Confirmed in H01, H03, H08, H10, H13, H17, H18, H19.

**Unresolved Case**:  
- **BOTH_LEFT** behavior is inconsistent in some sources (e.g., H05, H07). Further evidence is needed.

---

### **K3 (Green)**
- **BOTH_RIGHT**: Swap the two Green cards with the cards in the left half (positions 1–3).
- **BOTH_LEFT**: Swap the two Green cards with the cards in the right half (positions 4–6).
- **SPLIT**: Move the left Green card to the right half (positions 4–6), and the right Green card remains in the right half.

**Supporting Evidence**:  
- Confirmed in H01, H03, H06, H10, H13, H17, H18, H19.

**Unresolved Case**:  
- **SPLIT** behavior in H01 (swap to end/fourth) conflicts with H02 (swap), H05 (move to right), and H07 (swap). Further testing is required.

---

## Resolved Conflicts

- **K1 (SPLIT)**: Consistently moves the left Red card to the right half (positions 4–6), with the right Red card remaining in the right half.
- **K2 (BOTH_RIGHT)**: No change to the queue, as confirmed in H01, H03, H08, H13, H17, H18, H19.
- **K3 (BOTH_RIGHT)**: Swap with the left half (positions 1–3), as confirmed in H01, H03, H06, H10, H13, H17, H18, H19.

---

## Unresolved Cases

1. **K2 (BOTH_LEFT)**: Behavior is inconsistent. Some sources (e.g., H05, H07) suggest no change, while others (e.g., H08, H13) suggest swapping with the right half.
2. **K3 (SPLIT)**: Conflicting rules exist. Some sources (e.g., H01, H02) suggest swapping, while others (e.g., H05, H07) suggest moving to the right half.
3. **K1 (BOTH_LEFT)**: Some sources (e.g., H05, H07) suggest swapping with the right half, while others (e.g., H03, H10) suggest swapping with the left half.

---

## Final Notes

- **Terminal Reward**: If the goal state is reached within the budget, the attempt ends with reward 1. Otherwise, the reward is 0.
- **Budget Constraints**: Each key press consumes one action. Exceeding the budget results in a reward of 0.
- **Rearrangement Rules**: Rules are applied based on the positions of the two cards of the color before each press. The same key and branch use the same rearrangement rule throughout the instance.