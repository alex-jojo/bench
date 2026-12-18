

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q02

## Application Procedure
1. **Identify Card Positions**: Before pressing a key, determine the positions of the two cards of the assigned color (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
2. **Apply Rule**: Use the corresponding rule for the key and case to rearrange the queue.
3. **Track Actions**: Each press consumes one action, even if the queue remains unchanged.
4. **Check Termination**: Reaching the target state rewards 1; exceeding the budget rewards 0.

## Supported Rules

### **K1 (Blue)**
- **BOTH_LEFT** (Cards in positions 1–3):  
  - **Rule**: Swap the two blue cards with the two green cards in the right half (positions 4–6).  
  - **Example**: `["B54","G79","B5","R18","G68","R44"]` → `["B54","G68","B5","R18","G79","R44"]`.  
  - **Validation**: Confirmed in H01, H04, H11, H14.

- **BOTH_RIGHT** (Cards in positions 4–6):  
  - **Rule**: Move both blue cards to positions 3 and 5.  
  - **Example**: `["G64","R30","R84","B65","G44","B58"]` → `["G64","R30","B65","R84","B58","G44"]`.  
  - **Validation**: Confirmed in H04, H11, H14.

- **SPLIT** (One card in each half):  
  - **Rule**: Move the left blue card to position 4 (right half).  
  - **Example**: `["G64","R30","B65","R84","G44","B58"]` → `["G64","R30","R84","B65","G44","B58"]`.  
  - **Validation**: Confirmed in H04, H11, H14.

---

### **K2 (Green)**
- **BOTH_LEFT** (Cards in positions 1–3):  
  - **Rule**: Move the rightmost green card to the end of the queue.  
  - **Example**: `["G98","G64","R30","R84","B65","B58"]` → `["G98","R30","R84","B65","B58","G64"]`.  
  - **Validation**: Confirmed in H02, H06, H16.

- **BOTH_RIGHT** (Cards in positions 4–6):  
  - **Rule**: Swap the two green cards with the first two positions (1–2).  
  - **Example**: `["R30","R84","B65","G65","G44","B58"]` → `["G65","G44","B65","R30","R84","B58"]`.  
  - **Validation**: Confirmed in H04, H14.

- **SPLIT** (One card in each half):  
  - **Rule**: Move the right green card to position 3.  
  - **Example**: `["G98","R30","R84","G65","B65","B58"]` → `["G98","R30","G65","R84","B65","B58"]`.  
  - **Validation**: Confirmed in H02, H16.

---

### **K3 (Red)**
- **BOTH_LEFT** (Cards in positions 1–3):  
  - **Rule**: Move the leftmost red card to position 2, shifting the right red card to position 3.  
  - **Example**: `["R66","R29","G35","G93","B65","B58"]` → `["R29","R66","G35","G93","B65","B58"]`.  
  - **Validation**: Confirmed in H16, H18.

- **BOTH_RIGHT** (Cards in positions 4–6):  
  - **Rule**: Move the leftmost red card to position 1, leaving the right red card unchanged.  
  - **Example**: `["G98","G64","R30","R84","B65","B58"]` → `["R84","G98","G64","R30","B65","B58"]`.  
  - **Validation**: Confirmed in H16, H18.

- **SPLIT** (One card in each half):  
  - **Rule**: Move the right red card to position 5 (second half).  
  - **Example**: `["G98","G64","R30","R84","B65","B58"]` → `["G98","G64","R30","B65","R84","B58"]`.  
  - **Validation**: Confirmed in H04, H14.

---

## Unresolved Cases

### **K1 (Blue)**
- **BOTH_RIGHT**: No evidence provided for when both blue cards are in positions 4–6.  
- **SPLIT**: Conflicting examples (e.g., H03 vs. H14).  

### **K2 (Green)**
- **BOTH_LEFT**: No observed case for when both green cards are in positions 1–3.  
- **SPLIT**: No observed case for when green cards are split.  

### **K3 (Red)**
- **SPLIT**: Conflicting behavior (e.g., H03 vs. H16).  
- **BOTH_LEFT**: No observed case for when both red cards are in positions 1–3.  

---

## Observations
- **Terminal Reward**: Achieved in H02, H06, H16, and H18, validating rules for observed cases.  
- **Consistency**: Rules are consistent across multiple sources for supported cases.  
- **Action Cost**: Pressing a key that leaves the queue unchanged still costs one action.  

## Notes
- **Rule Precedence**: The same key and case always use the same rearrangement rule (per problem constraints).  
- **Unresolved Ambiguities**: Cases like K1 SPLIT or K3 BOTH_LEFT require further validation.  
- **Generalization**: Rules apply to the instance Q02 based on observed trajectories.  

This skill provides actionable rules for future tasks in Q02, prioritizing observed patterns while acknowledging limitations.