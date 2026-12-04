# Queue Rearrangement for K1 (B) - BOTH_LEFT Configuration  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K1 (which inspects color B) when both blue cards are in positions 1–3 (BOTH_LEFT configuration).  

## Possible Strategies  
Apply the configuration-specific rule for K1/B/BOTH_LEFT, derived from observed patterns in instance Q12.  

## Retrieved Lessons  
- **color-configuration-based-queue-rearrangement-framework**: Provides schema for identifying target cards, classifying configurations, and applying rules.  
- **state-prediction-q12-h01**: Observes that pressing K1 (B) in BOTH_LEFT swaps the card in position 2 with the card in position 4.  

## Execution Checklist  
1. **Identify Blue Cards**: Confirm both blue cards (B35, B36) are in positions 1–3 (current positions 2 and 3).  
2. **Validate Configuration**: Ensure the case is BOTH_LEFT (both blue cards in positions 1–3).  
3. **Apply Rule**: Swap the card in position 2 (B35) with the card in position 4 (R21).  
4. **Generate Result**: The queue becomes [G23, R21, B36, B35, R80, G98].  

## Cautions  
- Rules are instance-specific and may not generalize beyond Q12.  
- No explicit rule exists for K1/BOTH_LEFT in other retrieved skills; this relies on h01’s observed pattern.  
- If the configuration is misclassified (e.g., SPLIT instead of BOTH_LEFT), the rule will fail.  

Current observations and environment feedback always override this skill.