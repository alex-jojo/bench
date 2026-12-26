---
name: state-prediction-q05-h15
description: |
  Applies color-position rearrangement rules with reuse of standardized positional logic
---

### Skill: Color-Position Rearrangement with Standardized Rules

#### **Supported Rules**
1. **General Rule**  
   - [reuse skill: color-position-rearrangement | when: color | provides: position-based rearrangement]  
   - **Observation**: Trajectory H15 uses this rule to handle positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT) as defined in the standardized skill.  

#### **Unresolved Cases**
- **K1 (B) - SPLIT**: No examples exist in the trajectory to test this case. The shared skill's rule for SPLIT (swap left/right halves) remains valid.  

#### **Evidence-Based Limitations**
- Rules are derived from H15 steps. The terminal reward of 0 confirms the trajectory failed to reach the goal within the budget, highlighting the need for additional steps or adjustments.  

#### **Workflow**
1. Identify the key press (K1, K2, K3) and its associated color (B, R, G).  
2. Determine the positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
3. [reuse skill: color-position-rearrangement | when: color | provides: position-based rearrangement] to execute the standardized rule for the positional state.  
4. Cost one action regardless of queue changes.  

#### **Verification**
- Confirm the positional state of the color cards before and after the action.  
- Ensure the rearrangement follows the shared rule for the identified state.  
- Verify the action cost is applied.  

#### **Constraints / Guardrails**
- The same key and positional state always use the same rearrangement rule from the shared skill.  
- The action costs one action even if the queue remains unchanged.  
- This skill assumes consistent behavior across all instances for the same color and positional state.
