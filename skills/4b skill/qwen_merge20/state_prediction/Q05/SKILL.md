

```markdown
# Key Press Rearrangement Rules for Instance Q05

## Application Procedure
Before each key press, identify the two cards of the inspected color (B, R, G). Determine their positions:
- **BOTH_LEFT**: Both in positions 1–3.
- **BOTH_RIGHT**: Both in positions 4–6.
- **SPLIT**: One in each half.

Apply the following rules based on the key and branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).

---

## Conditional Rules

### **K1 (Blue)**
- **BOTH_LEFT**: Move the two Blue cards to the right half (positions 4–6).  
  - Example: Blue cards at 1–2 → move to 4–6.
- **BOTH_RIGHT**: Move the two Blue cards to the left half (positions 1–3).  
  - Example: Blue cards at 4–6 → move to 1–3.
- **SPLIT**: Swap the two Blue cards.  
  - If one is in the left half and the other in the right, swap their positions.  
  - **Note**: Specific movement rules vary (e.g., move left card to front, swap to 1 and 5, etc.).  

---

### **K2 (Red)**
- **BOTH_LEFT**: Move the two Red cards to the right half (positions 4–6).  
  - Example: Red cards at 1–2 → move to 4–6.
- **BOTH_RIGHT**: Move the two Red cards to the left half (positions 1–3).  
  - Example: Red cards at 4–6 → move to 1–3.
- **SPLIT**: Swap the two Red cards.  
  - **Note**: In some cases (e.g., step 1 in H20), the cards may remain unchanged, suggesting exceptions or untested rules.  

---

### **K3 (Green)**
- **BOTH_LEFT**: Move the two Green cards to the right half (positions 4–6).  
  - Example: Green cards at 1–2 → move to 4–6.
- **BOTH_RIGHT**: Move the two Green cards to the left half (positions 1–3).  
  - Example: Green cards at 4–6 → move to 1–3.
- **SPLIT**: Swap the two Green cards.  
  - **Note**: Specific movement rules vary (e.g., move left card to front, swap to 1 and 5, etc.).  

---

## Unresolved Cases
1. **K2 (Red) in SPLIT**: In step 1 of H20, Red cards remained unchanged despite being split, suggesting an exception or untested rule.
2. **K3 (Green) in BOTH_LEFT**: In step 3 of H17, Green cards were in the right half and remained unchanged after pressing K3, contradicting the "move to left" rule.
3. **K1 (Blue) in SPLIT**: Some sources (e.g., H09, H10) describe specific movement rules (e.g., left card to front, right card to left), while others (e.g., H01, H14) describe general swapping. The exact mechanism remains ambiguous.

---

## Supported Rules
- **BOTH_LEFT/RIGHT**: Move cards to the opposite half.
- **SPLIT**: Swap the two cards of the inspected color.
- **Terminal Reward**: Reaching a recorded target ends the attempt with reward 1. Exceeding the budget yields 0.

---

## Notes
- **Action Cost**: Each key press costs one action, even if the queue remains unchanged.
- **Card Movement**: When swapping, the exact positions depend on the key and the split scenario. For example, K1 may swap to front/back, K3 may swap to 1/5, etc.
- **Consistency**: Most sources agree that **BOTH_LEFT/RIGHT** moves cards to the opposite half and **SPLIT** swaps them. Discrepancies in specific movement rules (e.g., H09, H10, H11) suggest unresolved cases.

```