

```markdown
# Skill: Color-Specific Rearrangement Rules for Key Presses (Instance Q12)

## Application Procedure
Before pressing a key, determine the **color** (via `inspection_colors`) and the **position case** of its two cards:
- **BOTH_LEFT**: Both cards in positions 1–3.
- **BOTH_RIGHT**: Both cards in positions 4–6.
- **SPLIT**: One card in each half.

Apply the corresponding rule for the key and case. If the case is **unresolved**, prioritize rules with explicit evidence and note ambiguities.

---

## Conditional Rules

### **K1 (Blue)**
- **BOTH_LEFT**:  
  - Move both Blue cards to the **right half** (positions 4–6).  
  - *Evidence*: H01 (step 2), H02 (step 1), H03 (step 1), H07 (step 2).  
  - *Unresolved*: H05 (shift right), H12 (move to left).  

- **BOTH_RIGHT**:  
  - Move both Blue cards to the **left half** (positions 1–3).  
  - *Evidence*: H02 (step 1), H03 (step 1), H07 (step 3), H12 (step 1).  
  - *Unresolved*: H05 (move left to leftmost, right to rightmost), H16 (move one to left).  

- **SPLIT**:  
  - Move **both Blue cards to the right half** (positions 4–6).  
  - *Evidence*: H02 (step 4), H03 (step 2), H07 (step 1), H11 (step 1), H14 (step 2).  
  - *Unresolved*: H03 (move left to right), H04 (swap), H05 (move left to leftmost), H09 (move left to right), H16 (move left to right).  

---

### **K2 (Green)**
- **BOTH_LEFT**:  
  - Move both Green cards to the **front** (positions 1–2).  
  - *Evidence*: H02 (step 4), H03 (step 4), H07 (step 1), H09 (step 1), H12 (step 2).  
  - *Unresolved*: H05 (move left to leftmost), H14 (move to opposite half).  

- **BOTH_RIGHT**:  
  - Move both Green cards to the **left half** (positions 1–3).  
  - *Evidence*: H02 (step 3), H03 (step 2), H07 (step 2), H09 (step 2), H12 (step 2).  
  - *Unresolved*: H05 (move right to front), H16 (move one to left).  

- **SPLIT**:  
  - Move **both Green cards to the right half** (positions 4–6).  
  - *Evidence*: H02 (step 1), H03 (step 2), H07 (step 2), H11 (step 1), H14 (step 2).  
  - *Unresolved*: H03 (move right to left), H04 (swap), H05 (move left to leftmost), H09 (move left to right), H16 (move left to right).  

---

### **K3 (Red)**
- **BOTH_LEFT**:  
  - Shift the two Red cards **right by one position**.  
  - *Evidence*: H05 (step 1), H09 (step 2), H10 (step 1).  
  - *Unresolved*: H02 (swap), H04 (swap), H07 (swap), H12 (swap), H20 (swap first/last).  

- **BOTH_RIGHT**:  
  - Move both Red cards to the **left half** (positions 1–3).  
  - *Evidence*: H02 (step 3), H03 (step 1), H07 (step 2), H12 (step 1).  
  - *Unresolved*: H05 (move right to front), H20 (swap first/last).  

- **SPLIT**:  
  - Move the **right Red card to the left half** (positions 1–3).  
  - *Evidence*: H01 (step 1), H03 (step 1), H09 (step 1), H10 (step 1), H14 (step 1), H15 (step 1).  
  - *Unresolved*: H02 (move left to front), H03 (move left to front), H04 (swap), H05 (swap), H07 (swap), H11 (move right to end), H17 (move left to right), H20 (move left to front).  

---

## Unresolved Cases
- **K1 (Blue) - BOTH_LEFT**: Conflicting rules (move to right vs. move to left).  
- **K1 (Blue) - SPLIT**: Multiple rules (move both to right, swap, move left to right).  
- **K2 (Green) - BOTH_LEFT**: Conflicting rules (move to front vs. move to left).  
- **K2 (Green) - SPLIT**: Multiple rules (move both to right, swap, move left to right).  
- **K3 (Red) - BOTH_LEFT**: Conflicting rules (shift right vs. swap).  
- **K3 (Red) - SPLIT**: Conflicting rules (move right to left, swap, move left to right).  

---

## Caveats
- Rules are derived from observed cases in the provided trajectories.  
- **Same key and case** always use the **same rearrangement rule** (confirmed by consistent behavior).  
- **Unresolved cases** may require additional data for validation.  
- **Action costs**: Even unchanged queues cost one action; prioritize efficiency.  

---

## Example
- **K3 (Red) in SPLIT**: If Red cards are at positions 2 (left) and 5 (right), press K3 to move the right Red card (position 5) to the left half (e.g., position 4).  
- **K1 (Blue) in BOTH_LEFT**: If Blue cards are at positions 1 and 3, press K1 to move both to positions 4 and 5.  

```