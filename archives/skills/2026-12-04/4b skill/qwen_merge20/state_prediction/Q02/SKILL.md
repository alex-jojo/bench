

```markdown
# Key-Color Rearrangement Skill for Queue Instance Q02

## Application Procedure
1. **Identify the Color Inspected by the Key**:  
   - **K1**: Blue (B)  
   - **K2**: Green (G)  
   - **K3**: Red (R)  
   - Pressing a key affects the two cards of the inspected color.

2. **Determine the Positions of the Inspected Color's Cards**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **SPLIT**: One card in each half (1–3 and 4–6).  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  

3. **Apply the Rearrangement Rule**:  
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards within the same half.  
   - **SPLIT**: Move the two cards to opposite halves (e.g., one to the left, one to the right).  
   - The same key and case always use the same rule based on the positions of the color's cards.  

4. **Cost and Outcome**:  
   - Each press costs one action, even if the queue remains unchanged.  
   - Reaching a recorded target ends the attempt with reward 1.  
   - Exhausting the budget elsewhere earns 0.  

---

## Conditional Rules
### **BOTH_LEFT or BOTH_RIGHT**  
- **Swap the two cards within the same half**.  
  - Example: Pressing **K1 (B)** when both B cards are in positions 1–3 swaps them.  

### **SPLIT**  
- **Move the two cards to opposite halves**.  
  - **Example 1**: Pressing **K1 (B)** with split cards (positions 3 and 5) moves one to the left and one to the right.  
  - **Example 2**: Pressing **K2 (G)** with split cards (positions 2 and 6) moves one to the left and one to the right.  
  - **Note**: The exact movement (e.g., swapping, moving to ends) may vary, but the rule ensures the cards are in different halves.  

---

## Unresolved Cases
1. **SPLIT Movement Conflicts**:  
   - Some sources suggest moving the right card to the end (e.g., H13, H14), while others imply swapping (e.g., H05, H07).  
   - The exact mechanics for SPLIT are not fully consistent across all cases.  

2. **Color-Inspection Discrepancy**:  
   - **H01** states that pressing **K1 (B)** swaps **G** cards, which contradicts the expected behavior.  
   - This suggests a potential inconsistency in the rules or an alternative explanation (e.g., the action affects a different color).  

3. **Key-Case Consistency**:  
   - The rule that the same key and case always use the same rearrangement rule is supported by most sources, but exceptions exist (e.g., H07 step 3, where B cards in the left half split after pressing).  

---

## Supported Observations
- **Successful Outcomes**:  
  - Rules for **BOTH_LEFT** and **SPLIT** (e.g., H05, H07, H12, H17, H19) lead to the goal being achieved.  
  - The skill is validated by trajectories where the final queue matches the target state.  

- **Failed Outcomes**:  
  - Some sources (e.g., H04, H13, H14) show that the rules do not reliably achieve the target, indicating unresolved cases.  

---

## Final Notes
- **Action Cost**: Always costs one action, even if the queue remains unchanged.  
- **Goal Achievement**: Reaching the target state ends the attempt with reward 1.  
- **Budget Exhaustion**: If the budget is exhausted without achieving the target, reward is 0.  

This skill synthesizes the most consistent rules from the sources, while acknowledging unresolved conflicts in specific cases. The same key and case always use the same rearrangement rule based on the positions of the color's cards.  
```