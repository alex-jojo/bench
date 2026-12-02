

```markdown
# Key Press Rearrangement Skill for Instance Q09

## Application Procedure

1. **Identify the two cards of the color assigned to the chosen key (K1: R, K2: B, K3: G).**
2. **Determine the current positions of the two cards:**
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half (positions 1–3 and 4–6).
3. **Apply the following rules based on the case:**
   - **BOTH_LEFT or BOTH_RIGHT**: Swap the two cards to the opposite half.
   - **SPLIT**: Swap the two cards with each other.
4. **If the queue reaches the target state, the attempt ends with reward 1.**
5. **If the budget is exhausted without reaching the target, the attempt ends with reward 0.**

---

## Conditional Rules

### **BOTH_LEFT (Both cards in positions 1–3)**
- **K1 (R)**: Swap R cards to positions 4–6.
- **K2 (B)**: Swap B cards to positions 4–6.
- **K3 (G)**: Swap G cards to positions 4–6.

### **BOTH_RIGHT (Both cards in positions 4–6)**
- **K1 (R)**: Swap R cards to positions 1–3.
- **K2 (B)**: Swap B cards to positions 1–3.
- **K3 (G)**: Swap G cards to positions 1–3.

### **SPLIT (One card in each half)**
- **K1 (R)**: Swap R cards.
- **K2 (B)**: Swap B cards.
- **K3 (G)**: Swap G cards.

---

## Supported Cases

- **BOTH_LEFT/BOTH_RIGHT**: Consistently swapped to the opposite half across multiple sources (H01, H03, H06, H07, H09, H10, H12, H14, H15, H19).
- **SPLIT**: Swapped with each other in most sources (H10, H12, H14, H15, H19), though some sources (H01, H03, H06, H07, H09) suggest movement to the left half.

---

## Unresolved Cases

- **SPLIT for K1 (R)**: Some sources (H01, H03, H06, H07, H09) indicate movement to the left half, while others (H10, H12, H14, H15, H19) indicate swapping. This discrepancy remains unresolved.
- **SPLIT for K3 (G)**: Some sources (H01, H03, H06, H07, H09) suggest movement to the left half, while others (H10, H12, H14, H15, H19) indicate swapping. This discrepancy remains unresolved.

---

## Notes

- **Same Key/Case Rule**: The same rearrangement rule applies for a key and case throughout the instance. Conflicting sources for SPLIT cases are noted as unresolved.
- **Terminal Reward**: A reward of 1 is given if the target state is reached; 0 otherwise, even if the rules are applied correctly.
- **Generalization**: The skill assumes the "swap" rule for SPLIT cases, but exceptions (movement to left half) are acknowledged as unresolved based on conflicting sources.

```