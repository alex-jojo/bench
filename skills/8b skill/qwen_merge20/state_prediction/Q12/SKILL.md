

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q12

## Application Procedure
Before pressing a key, determine the color (via `inspection_colors`) and the positions of its associated cards. Classify the case as BOTH_LEFT, BOTH_RIGHT, or SPLIT. Apply the corresponding rule based on the following conditional rules. If no rule applies, treat it as unresolved.

---

## Conditional Rules

### **Key K1 (Color B)**
#### **BOTH_LEFT** (both B cards in positions 1–3)
- **Rule:** Swap the second B card (position 2) with the card in position 4.
  - *Example:* If B cards are at positions 1 and 2, swap position 2 with position 4.
  - *Evidence:* H01, H03, H07.
- **Unresolved:** No observed case where both B cards are in positions 1–3.

#### **BOTH_RIGHT** (both B cards in positions 4–6)
- **Rule:** Move the right B card to the previous position (position 5), leaving the left B card in position 4.
  - *Example:* If B cards are at positions 5 and 6, move position 6 to 5.
  - *Evidence:* H02, H08, H16.
- **Unresolved:** Conflicting behavior observed in H04 (swapped with non-B cards).

#### **SPLIT** (one B card in each half)
- **Rule:** Move the left B card to the next position (increment its index by 1).
  - *Example:* If B cards are at positions 2 (left) and 5 (right), move position 2 to 3.
  - *Evidence:* H03, H07, H10, H11, H17, H20.
- **Unresolved:** In H05, pressing K1 when B cards are in SPLIT positions resulted in no change.

---

### **Key K2 (Color G)**
#### **BOTH_LEFT** (both G cards in positions 1–3)
- **Rule:** Move the left G card to position 3, swapping with the card at position 3.
  - *Example:* If G cards are at positions 1 and 2, move position 1 to 3.
  - *Evidence:* H03, H09, H17, H20.
- **Unresolved:** In H04, pressing K2 when both G cards are in positions 1–3 resulted in a conflicting swap.

#### **BOTH_RIGHT** (both G cards in positions 4–6)
- **Rule:** Move the left G card to position 1, swapping with the card at position 1.
  - *Example:* If G cards are at positions 5 and 6, move position 5 to 1.
  - *Evidence:* H02, H04, H09, H12, H13, H15, H17, H20.
- **Unresolved:** In H06, pressing K2 when both G cards are in positions 4–6 resulted in no change.

#### **SPLIT** (one G card in each half)
- **Rule:** Move the left G card to position 3, swapping with the card at position 3.
  - *Example:* If G cards are at positions 2 (left) and 6 (right), move position 2 to 3.
  - *Evidence:* H02, H03, H04, H09, H13, H17, H20.
- **Unresolved:** In H06, pressing K2 when G cards are in SPLIT positions resulted in a conflicting swap (position 1 to 6).

---

### **Key K3 (Color R)**
#### **BOTH_LEFT** (both R cards in positions 1–3)
- **Rule:** Swap the two R cards with the cards in positions 4 and 5 (swap positions 1↔4, 2↔5).
  - *Example:* If R cards are at positions 1 and 2, swap with positions 4 and 5.
  - *Evidence:* H02, H03, H05, H07, H12, H15, H17, H20.
- **Unresolved:** In H04, pressing K3 when both R cards are in positions 1–3 resulted in no change.

#### **BOTH_RIGHT** (both R cards in positions 4–6)
- **Rule:** Swap the first R card (position 4) with the last card in the queue (position 6).
  - *Example:* If R cards are at positions 5 and 6, swap position 5 with position 6.
  - *Evidence:* H02, H03, H07, H09, H12, H13, H15, H17, H20.
- **Unresolved:** In H04, pressing K3 when both R cards are in positions 4–6 resulted in no change.

#### **SPLIT** (one R card in each half)
- **Rule:** Move the right R card to the end (position 6), swapping with the card at position 6.
  - *Example:* If R cards are at positions 2 (left) and 5 (right), move position 5 to 6.
  - *Evidence:* H02, H03, H04, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H17, H18, H20.
- **Unresolved:** In H05, pressing K3 when R cards are in SPLIT positions resulted in no change.

---

## Unresolved Cases
1. **K1 (BOTH_LEFT):** Conflicting behavior observed in H04 (swapped with non-B cards) vs. H03 (swapped position 2↔4).
2. **K2 (BOTH_LEFT):** In H04, pressing K2 when both G cards are in positions 1–3 resulted in a conflicting swap.
3. **K3 (BOTH_LEFT):** In H04, pressing K3 when both R cards are in positions 1–3 resulted in no change.
4. **K3 (BOTH_RIGHT):** In H04, pressing K3 when both R cards are in positions 4–6 resulted in no change.
5. **K3 (SPLIT):** In H05, pressing K3 when R cards are in SPLIT positions resulted in no change.

---

## Notes
- Rules are derived from observed steps in the trajectory (e.g., H01–H20) and are consistent within their respective cases.
- Unresolved cases may require further testing or context-dependent rules.
- The terminal reward (0 or 1) does not affect the validity of the rules, which are based on observed transitions.
```