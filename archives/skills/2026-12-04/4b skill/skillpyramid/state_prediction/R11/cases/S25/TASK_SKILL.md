# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) when the initial track state is empty. Determine if the track between B and E is added or removed and classify the station pair before the press.

## Possible Strategies
1. **Identify the inspection pair**: K3 corresponds to track BE.  
2. **Determine the current state**: Before pressing, no tracks exist, so BE is disconnected.  
3. **Apply the toggle rule**: Pressing K3 adds the track between B and E (since it is absent).  
4. **Classify the pair**: Before the press, BE is disconnected; after the press, it is direct.  

## Retrieved Lessons
- **track-toggle-by-inspection-pair**: Pressing K3 toggles the track between B and E.  
- **state-prediction-r11-h07**: The pair BE is classified as indirect before the press (though this contradicts the empty state, as no tracks exist).  
- **state-prediction-r11-h20**: The rule that the same button always edits the same pair (BE for K3) takes precedence over anomalies in trajectories.  

## Execution Checklist
- **Current Track State**: Empty (before: []).  
- **Button Press**: K3 (BE).  
- **Action**: Add track BE (since it is absent).  
- **Resulting Tracks**: [BE].  
- **Classification Before Press**: Disconnected (no route between B and E).  
- **Classification After Press**: Direct (track BE is present).  

## Cautions
- The initial track state overrides prior assumptions.  
- Anomalies in trajectories (e.g., adding AE instead of BE) are unresolved but do not override the rule that K3 toggles BE.  
- Verify that the button press logic aligns with the inspection pair (BE) and not other tracks.  

Current observations and environment feedback always override this skill.