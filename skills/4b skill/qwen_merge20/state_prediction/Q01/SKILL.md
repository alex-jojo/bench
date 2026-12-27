

# Key-Color Rearrangement Skill for Instance Q01

## Application Procedure

1. **Determine the Branch**:  
   - For the chosen key (K1: R, K2: B, K3: G), identify the branch based on the positions of the two cards of the inspected color:  
     - **BOTH_LEFT**: Both cards in positions 1–3.  
     - **BOTH_RIGHT**: Both cards in positions 4–6.  
     - **SPLIT**: One card in each half.  

2. **Apply the Rule**:  
   - Use the branch-specific rule for the key. If a rule is unresolved, follow the most supported rule from the sources.  

3. **Execute the Action**:  
   - For **swap**, exchange the two specified cards.  
   - For **move**, remove the specified card and insert it at the specified end (front or end), keeping the other five cards in order.  
   - A **no-op** (no change) is allowed if the rule does not apply, but it still costs one action.  

---

## Conditional Rules

### **K1 (Red)**  
- **BOTH_LEFT**: Swap the two red cards (positions 1–3).  
- **BOTH_RIGHT**: Swap the two red cards (positions 4–6).  
- **SPLIT**: Move the **right red card to the front** (position 1).  

### **K2 (Blue)**  
- **BOTH_LEFT**: Swap the two blue cards (positions 1–3).  
- **BOTH_RIGHT**: Move the **right blue card to the front** (position 1).  
- **SPLIT**: Swap the two blue cards (positions 1–3 and 4–6).  

### **K3 (Green)**  
- **BOTH_LEFT**: Swap the two green cards (positions 1–3).  
- **BOTH_RIGHT**: Swap the two green cards (positions 4–6).  
- **SPLIT**: Move the **right green card to the end** (position 6).  

---

## Unresolved Cases

1. **K1 (Red)**:  
   - **BOTH_RIGHT**: Some sources (H01, H03, H08, H12, H16, H19, H20) support moving the right red card to the front, while others (H02, H04, H05, H06, H07, H09, H13, H14, H15, H17, H18) suggest swapping.  
   - **SPLIT**: Conflicting rules exist (move right to front vs. swap).  

2. **K2 (Blue)**:  
   - **BOTH_RIGHT**: Some sources (H01, H03, H08, H12, H16, H19, H20) support moving the right blue card to the front, while others (H09, H13, H15, H18) suggest moving the right blue card to the end.  
   - **SPLIT**: Conflicting rules exist (swap vs. move right to end).  

3. **K3 (Green)**:  
   - **BOTH_LEFT**: Some sources (H01, H03, H08, H12, H16, H19, H20) support swapping, while others (H09, H13, H15, H18) suggest moving the right green card to the end.  
   - **SPLIT**: Conflicting rules exist (move right to end vs. swap).  

4. **K1 (Red) in BOTH_LEFT/BOTH_RIGHT**:  
   - Some sources (H01, H03, H08, H12, H16, H19, H20) support swapping, while others (H02, H04, H05, H06, H07, H09, H13, H14, H15, H17, H18) suggest moving the right card to the front.  

5. **K2 (Blue) in BOTH_LEFT/BOTH_RIGHT**:  
   - Some sources (H01, H03, H08, H12, H16, H19, H20) support moving the right card to the front, while others (H09, H13, H15, H18) suggest moving the right card to the end.  

6. **K3 (Green) in BOTH_LEFT/BOTH_RIGHT**:  
   - Some sources (H01, H03, H08, H12, H16, H19, H20) support swapping, while others (H09, H13, H15, H18) suggest moving the right card to the end.  

---

## Notes

- **Terminal Outcome**: The goal was successfully reached in some trajectories (reward = 1), confirming the rules in those cases. Failed episodes (reward = 0) indicate that the rules may not have been sufficient to achieve the target queue in all scenarios.  
- **No-Op Actions**: Pressing a key when the two cards are in a branch not explicitly covered by the rules (e.g., K3 in SPLIT) may result in no change, but it still costs one action.  
- **Consistency**: The same key and branch always use the same rule, but the sources show conflicting rules for some cases, requiring further evidence to resolve.  

This skill synthesizes the most supported rules from the sources while highlighting unresolved cases for further testing.