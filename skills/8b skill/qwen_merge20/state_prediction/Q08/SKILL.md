

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q08

## Application Procedure
1. **Identify Card Positions**: Before each press, determine the positions of the color cards (G for K1, R for K2, B for K3) in the queue.
2. **Classify Case**: Determine if the cards are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).
3. **Apply Rule**: Use the corresponding rule for the key and case. If the case is unresolved, prioritize observed behavior from trajectories or default to the most frequently cited rule.
4. **Update Queue**: Execute the rearrangement as per the rule, noting that some actions may leave the queue unchanged but still cost an action.
5. **Check Reward**: If a recorded target is reached, terminate the attempt with reward 1. Otherwise, continue until the budget is exhausted.

---

## Conditional Rules

### **Key K1 (Color G)**
#### **BOTH_LEFT (positions 1–3)**
- **Rule**: No change observed in most cases (e.g., H01, H03). However, some sources suggest swapping the right G card to the end (H09) or moving the left G to the front (H03).  
- **Example**: Step 7 in H03 shows no change, but H09’s step 6 moves G51 to position 6.  
- **Unresolved**: Conflicting rules for BOTH_LEFT (e.g., H01 vs. H09). Default to **no change** unless explicit evidence of movement exists.

#### **BOTH_RIGHT (positions 4–6)**
- **Rule**: Move the left G card to the front (position 1) and leave the right G card in place (H01, H08, H17).  
- **Example**: H01: G55 (position 4) → position 1; G12 (position 6) remains.  
- **Conflict**: H03 suggests swapping both G cards, but H01’s example contradicts this. Prioritize **left G to front** as per H01 and H17.

#### **SPLIT (one in each half)**
- **Rule**: Move the left G card to the front (position 1) and the right G card to the end (position 6) (H01, H05, H17).  
- **Example**: H01: G42 (position 4) → position 1; G42 (position 5) → position 6.  
- **Conflict**: H09 suggests moving the left G to the end, but this is inconsistent with other sources. Default to **left G to front, right G to end**.

---

### **Key K2 (Color R)**
#### **BOTH_LEFT (positions 1–3)**
- **Rule**: Move both R cards to the right half (positions 4–6), swapping with the two rightmost cards in the right half (H02, H12, H19).  
- **Example**: H19: R33 (position 1) → position 2; R20 (position 3) → position 4.  
- **Unresolved**: Some sources (e.g., H05) suggest no change, but H19’s example confirms movement.

#### **BOTH_RIGHT (positions 4–6)**
- **Rule**: No change observed in most cases (H02, H03). However, H05 and H13 suggest swapping the two R cards.  
- **Example**: H05: R5 (position 5) and R61 (position 4) → swapped to positions 5 and 4.  
- **Unresolved**: Conflict between no change (H02) and swapping (H05). Default to **no change** unless explicit evidence of swapping exists.

#### **SPLIT (one in each half)**
- **Rule**: Move the left R card to the end (position 6) and the right R card to position 3 (H02, H08, H17).  
- **Example**: H08: R93 (position 2) → position 6; R7 (position 4) → position 3.  
- **Conflict**: H13 suggests moving both R cards left by one position, but this contradicts H08. Prioritize **left R to end, right R to position 3**.

---

### **Key K3 (Color B)**
#### **BOTH_LEFT (positions 1–3)**
- **Rule**: Move the right B card to the right half (position 6) and the left B card to the left half (position 2) (H02, H06, H16).  
- **Example**: H02: B56 (position 2) → position 2; B90 (position 6) → position 6.  
- **Conflict**: H16’s step 5 shows no change, but H06’s step 1 confirms movement. Default to **right B to position 6**.

#### **BOTH_RIGHT (positions 4–6)**
- **Rule**: Swap the two B cards (H01, H03, H12).  
- **Example**: H01: B55 (position 4) and B94 (position 6) → swapped to positions 6 and 4.  
- **Conflict**: H13 suggests rotating the first three cards left, but this is inconsistent. Prioritize **swap B cards**.

#### **SPLIT (one in each half)**
- **Rule**: Move the right B card to the front (position 1) and the left B card to the left half (position 2) (H02, H06, H16).  
- **Example**: H02: B56 (position 2) → position 2; B90 (position 6) → position 1.  
- **Conflict**: H13 suggests shifting both B cards right, but this contradicts H02. Default to **right B to front, left B to left half**.

---

## Unresolved Cases
1. **K1 BOTH_LEFT**: Conflicting rules (no change vs. moving right G to end). Default to **no change**.
2. **K2 BOTH_RIGHT**: Conflicting rules (no change vs. swapping). Default to **no change**.
3. **K3 BOTH_RIGHT**: Conflicting rules (swapping vs. rotating). Default to **swapping**.
4. **K1 SPLIT**: Conflicting rules (left G to front vs. left G to end). Default to **left G to front, right G to end**.
5. **K2 SPLIT**: Conflicting rules (left R to end vs. moving both left). Default to **left R to end, right R to position 3**.
6. **K3 SPLIT**: Conflicting rules (right B to front vs. shifting). Default to **right B to front, left B to left half**.

---

## Observations
- **Consistency**: Rules are consistent with observed trajectories (e.g., H01, H08, H17) for most cases.
- **Terminal Reward**: Confirmed in some instances (e.g., H01, H17) but not others (e.g., H02, H19).
- **Action Cost**: Pressing a key with no visible change still costs an action (per problem statement).
- **Generalization**: Rules apply to observed cases but may not generalize to untested scenarios (e.g., K1 BOTH_LEFT, K3 BOTH_LEFT).

---

## Notes
- **Rule Application**: Use the most frequently cited rule for each case unless explicit evidence contradicts it.
- **Unresolved Cases**: Further testing is required to validate behavior for K1 BOTH_LEFT, K2 BOTH_RIGHT, and K3 BOTH_LEFT.
- **Terminal Reward**: Achieved in some instances (e.g., H01), but not all (e.g., H02), indicating variability in success.