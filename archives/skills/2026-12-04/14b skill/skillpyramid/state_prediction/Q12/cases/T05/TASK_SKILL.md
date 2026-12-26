# Color-Queue Rearrangement for K2 (G) - BOTH_LEFT  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K2 (which inspects color G) when both G cards are in positions 1–3 (BOTH_LEFT).  

## Possible Strategies  
Apply the configuration-specific rule for K2 (G) when the green cards are in the left half: **rotate the left half (positions 1–3) right once**, moving the last element of the left half to the front. This rule is derived from observed behavior in instance Q12 (e.g., state-prediction-q12-h19).  

## Retrieved Lessons  
- **color-configuration-based-queue-rearrangement-framework**: Establishes the workflow for identifying target cards, classifying configurations, and applying rules.  
- **state-prediction-q12-h19**: Demonstrates that pressing K2 (G) with BOTH_LEFT cards rotates the left half right once (e.g., [G83, R35, G40] → [R35, G40, R88] when the third position is part of the left half).  

## Execution Checklist  
1. **Identify Target Cards**: Confirm both G cards are in positions 1–3.  
   - Current queue: `[G63, R15, G37, B38, B64, R55]` → G cards at positions 1 and 3.  
2. **Validate Configuration**: Verify BOTH_LEFT (positions 1–3).  
3. **Apply Rule**: Rotate the left half (positions 1–3) right once:  
   - Original left half: `[G63, R15, G37]` → rotated right once becomes `[G37, G63, R15]`.  
4. **Generate Result**: Combine rotated left half with unchanged right half (positions 4–6).  

## Cautions  
- Rules may vary between instances; this skill assumes the Q12-specific behavior observed in state-prediction-q12-h19.  
- Do not generalize to untested configurations (e.g., K2 with SPLIT or BOTH_RIGHT G cards).  

Current observations and environment feedback always override this skill.