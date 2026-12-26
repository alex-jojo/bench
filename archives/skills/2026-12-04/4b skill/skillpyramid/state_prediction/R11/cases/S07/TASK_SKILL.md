# Track State Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the inspection pair BE and current track configuration.

## Possible Strategies
1. **Identify the inspection pair** associated with K3 (BE).  
2. **Check current track state** for BE: if present, remove it; if absent, add it.  
3. **Classify the relationship** between B and E before the press (indirect).  
4. **Update the track map** by toggling BE and verify the final state.  

## Retrieved Lessons
- **BE is classified as indirect** before the press due to connectivity via A-C-E or A-D-E.  
- **K3 toggles the BE track** based on its current presence (per problem rules).  
- **Consistent button-edit mapping** is enforced: K3 always affects BE.  

## Execution Checklist
- **Current tracks**: AC, AD, AE, BD, CE, DE (BE is absent).  
- **Toggle BE**: Add BE (since it is not present).  
- **Final tracks**: AC, AD, AE, BD, CE, DE, BE.  
- **Verify classification**: BE is now direct (track exists).  

## Cautions
- Assumptions rely on consistent button-edit mapping (K3 always toggles BE).  
- Environmental anomalies (e.g., unintended track changes) may require further validation.  
- Always confirm the final state matches the goal configuration within the action budget.  

Current observations and environment feedback always override this skill.