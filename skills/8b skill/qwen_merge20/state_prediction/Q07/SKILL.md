

```markdown
# Comprehensive Skill: Color-Based Rearrangement Rules for Q07

## Application Procedure
1. **Before each press**, determine the current positions of the two cards of the color assigned to the key (K1: Blue, K2: Red, K3: Green).
2. **Classify the positions** as:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. **Apply the corresponding rule** based on the classification and key. 
4. **Record the action** and update the queue state. 
5. **Repeat** until the target is achieved (reward 1) or the budget is exhausted (reward 0).

## Conditional Rules

### **K1 (Blue)**
- **BOTH_LEFT** → Move both Blue cards to **SPLIT** (one in left, one in right).  
  - *Example*: Cards at positions 1 and 2 → move to positions 2 and 4.  
  - *Evidence*: H01, H05, H15.  
- **SPLIT** → Move both Blue cards to **BOTH_RIGHT**.  
  - *Example*: Cards at positions 2 and 5 → move to positions 5 and 6.  
  - *Evidence*: H01, H02, H05.  
- **BOTH_RIGHT** → No change (untested; observed no effect in trajectories).  
  - *Evidence*: H01, H02.  

### **K2 (Red)**
- **BOTH_LEFT** → Swap both Red cards with cards in the **right half**.  
  - *Example*: Cards at positions 1 and 2 → move to positions 3 and 5.  
  - *Evidence*: H03, H05, H15.  
- **SPLIT** → Move left Red card to the **right half**, right Red card to the **left half**.  
  - *Example*: Cards at positions 2 and 6 → move to positions 3 and 5.  
  - *Evidence*: H02, H05, H14.  
- **BOTH_RIGHT** → Move both Red cards to the **left half**.  
  - *Example*: Cards at positions 4 and 6 → move to positions 3 and 4.  
  - *Evidence*: H05, H15.  

### **K3 (Green)**
- **BOTH_LEFT** → Move both Green cards to the **front** (positions 1–2).  
  - *Example*: Cards at positions 1 and 2 → move to positions 1 and 2 (no change), or positions 1 and 3.  
  - *Evidence*: H03, H05, H15.  
- **SPLIT** → Move the right Green card to the **left half**, swapping with position 3.  
  - *Example*: Cards at positions 2 and 6 → move to positions 3 and 6.  
  - *Evidence*: H01, H02, H05.  
- **BOTH_RIGHT** → Move the left Green card to the **left half**, shifting right.  
  - *Example*: Cards at positions 5 and 6 → move to positions 4 and 6.  
  - *Evidence*: H05, H13.  

## Unresolved Cases
- **K1 in BOTH_RIGHT**: No observed effect (H01, H02).  
- **K2 in BOTH_LEFT**: Unconfirmed behavior (H03, H12).  
- **K3 in SPLIT (positions 2–4)**: No change in some cases (H05, H14).  
- **K3 in BOTH_RIGHT**: Unclear behavior (H03, H12).  
- **K1 in SPLIT (positions 2–4)**: Ambiguous effect (H02, H14).  

## Precedence and Exceptions
- **Consistent rules** apply for the same key and case (e.g., K1's BOTH_LEFT always triggers SPLIT).  
- **Idempotency**: Pressing a key may leave the queue unchanged (e.g., K3 in SPLIT in H05).  
- **Ambiguity**: Rules for untested cases (e.g., K1 in BOTH_RIGHT) may vary.  

## Notes
- **Trajectory evidence** (H01–H20) confirms rules for observed cases but does not guarantee universal applicability.  
- **Terminal reward** (0 or 1) indicates success or failure for the specific trajectory, not rule validity.  
- **Generalization**: Rules apply to the instance Q07 but may not extend to other scenarios.  

## Example Workflow
1. **Initial queue**: ["R81","G40","G72","B75","B87","R22"]  
   - K3 (Green) in BOTH_LEFT → Move to front: ["G40","G72","B75","B87","R22","R81"].  
2. **Next state**: ["G40","G72","B87","R22","R81","B75"]  
   - K1 (Blue) in SPLIT → Move to BOTH_RIGHT: ["G40","G72","R22","R81","B75","B87"].  
3. **Next state**: ["G40","B87","R22","R81","B75","G72"]  
   - K2 (Red) in BOTH_RIGHT → Move to left half: ["G40","B87","R22","R81","B75","G72"].  
4. **Goal achieved** (reward 1).  

This skill synthesizes observed patterns, acknowledges uncertainties, and provides actionable guidance for navigating the instance Q07.
```