

# Key-Color Rearrangement Skill for Instance Q12

## Application Procedure
1. **Identify the key (K1/B, K2/G, K3/R)** and the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the inspected color.
2. **Apply the corresponding rule** for the key and branch:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Execute the rearrangement** as per the rule, preserving the queue order unless specified otherwise.
4. **Record the state** after each press, and check if the target is reached (reward 1). If not, continue within the budget.

---

## Supported Rules

### **K1 (B - Blue)**
- **BOTH_LEFT**: 
  - **Rule**: Move the second B card to the right half (positions 4–6). 
  - **Example**: B cards in positions 1–3 → B1 stays, B2 moves to 4–6.
  - **Unresolved**: No evidence for BOTH_RIGHT behavior (e.g., B cards in 4–6).

- **SPLIT**: 
  - **Rule**: Move the right B card to the left (e.g., B42 and B53 swap when split).
  - **Note**: Some sources suggest moving both to the front or swapping, but this is inconsistent.
  - **Unresolved**: No evidence for SPLIT when both cards are in the right half (positions 4–6).

- **BOTH_RIGHT**: 
  - **Rule**: Swap the two B cards.
  - **Example**: B53 and B42 swap when both in right.
  - **Unresolved**: No evidence for SPLIT in right half.

---

### **K2 (G - Green)**
- **BOTH_LEFT**: 
  - **Rule**: No change (cards remain in their positions).
  - **Example**: G cards in 1–3 → no movement.
  - **Unresolved**: No evidence for SPLIT cases (e.g., G cards split).

- **SPLIT**: 
  - **Rule**: Move the right G card to the left (e.g., G42 and G53 swap when split).
  - **Note**: Some sources suggest moving both to the left or swapping with others.
  - **Unresolved**: No evidence for BOTH_RIGHT behavior (e.g., G cards in 4–6).

- **BOTH_RIGHT**: 
  - **Rule**: Move the first G card to the front (position 1).
  - **Example**: G50 (position 4) moves to 1, G2 (position 5) stays.
  - **Unresolved**: No evidence for SPLIT in right half.

---

### **K3 (R - Red)**
- **SPLIT**: 
  - **Rule**: Move the right R card to the left (e.g., R19 moves from 5 to 4).
  - **Note**: Some sources suggest moving both to the front or swapping with others.
  - **Unresolved**: No evidence for SPLIT when both cards are in the right half.

- **BOTH_LEFT**: 
  - **Rule**: Swap the two R cards.
  - **Example**: R cards in 1–3 → swap positions.
  - **Unresolved**: No evidence for BOTH_RIGHT behavior (e.g., R cards in 4–6).

- **BOTH_RIGHT**: 
  - **Rule**: Swap the two R cards with the first two positions.
  - **Example**: R cards in 4–6 → swap with positions 1–2.
  - **Unresolved**: No evidence for SPLIT in right half.

---

## Unresolved Cases
1. **K1 (B)**:
   - No evidence for BOTH_RIGHT behavior (e.g., B cards in 4–6).
   - No evidence for SPLIT when both cards are in the right half.

2. **K2 (G)**:
   - No evidence for BOTH_RIGHT behavior (e.g., G cards in 4–6).
   - No evidence for SPLIT cases (e.g., G cards split).

3. **K3 (R)**:
   - No evidence for BOTH_LEFT behavior (e.g., R cards in 1–3).
   - No evidence for BOTH_RIGHT behavior (e.g., R cards in 4–6).

4. **General Conflicts**:
   - **K1 (B)** in SPLIT: Some rules suggest moving the right card to the left, others say swap or move to the front.
   - **K2 (G)** in SPLIT: Rules vary between moving to the left or swapping with others.
   - **K3 (R)** in SPLIT: Rules conflict between moving the right card to the left or swapping with others.

---

## Terminal Outcome
- **Reward 0**: The goal was not reached within the budget in most trajectories, indicating the rules do not guarantee success in all scenarios.
- **Reward 1**: Achieved in some cases (e.g., H15), but this depends on the specific rules and branch combinations.

---

## Notes
- **Rule Consistency**: The rules are supported by the observed steps in the provided trajectories but may vary for untested cases.
- **Ambiguity**: Some rules (e.g., K1 in SPLIT) are not consistently defined across sources. The skill assumes the most supported rule for each branch unless otherwise noted.
- **Budget Constraint**: Even if the goal is reached, the reward is 0 if the budget is exhausted. The skill focuses on the rearrangement rules, not the outcome.