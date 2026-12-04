# Queue Prediction for K3 with Blue Cards in BOTH_RIGHT  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K3 (which inspects blue cards) when both blue cards are in positions 4–6 (BOTH_RIGHT), using instance-specific rules from Q08.  

## Possible Strategies  
1. Identify the two blue cards in the current queue.  
2. Confirm their positions fall in the BOTH_RIGHT case (positions 4–6).  
3. Apply the instance-specific rule for K3 in the BOTH_RIGHT configuration.  
4. Compute the new queue state based on the rule.  

## Retrieved Lessons  
- **color-position-inspection-and-action**: Provides the foundation for identifying card pairs and configurations.  
- **state-prediction-q08-h05**: Specifies that for Q08, K3 (B) in BOTH_RIGHT swaps positions 1 and 3.  
- **state-prediction-q08-h16**: Emphasizes that rules are instance-specific and must be applied as defined.  

## Execution Checklist  
1. **Verify Blue Card Positions**:  
   - Current queue: `R74, G22, G99, R55, B13, B50`  
   - Blue cards: `B13` (position 5), `B50` (position 6) → BOTH_RIGHT.  

2. **Apply Instance-Specific Rule**:  
   - From `state-prediction-q08-h05`, K3 (B) in BOTH_RIGHT swaps positions 1 and 3.  

3. **Compute New Queue**:  
   - Original: `[R74, G22, G99, R55, B13, B50]`  
   - Swap positions 1 and 3: `G99, G22, R74, R55, B13, B50`  

4. **Validate Rule Consistency**:  
   - Ensure the same rule is applied for K3/BOTH_RIGHT in this instance.  

## Cautions  
- Rules are instance-specific (Q08) and may not generalize to other instances.  
- No explicit rules are provided for untested configurations (e.g., K3 in SPLIT).  
- Avoid assuming rules from other keys (K1, K2) or configurations.  

Current observations and environment feedback always override this skill.