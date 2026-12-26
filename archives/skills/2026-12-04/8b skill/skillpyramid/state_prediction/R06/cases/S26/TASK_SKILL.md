# Track Classification Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the connectivity state (direct, indirect, or disconnected) of a station pair before pressing a button, based on the current track configuration and the inspection pair assigned to the button.

## Possible Strategies
1. **Check Direct Track Presence**: Verify if the track between the inspection pair stations exists in the current map.
2. **Evaluate Indirect Connectivity**: If no direct track exists, determine if an indirect route exists through other stations.
3. **Classify Relationship**: Assign the appropriate classification (direct, indirect, or disconnected) based on the above checks.

## Retrieved Lessons
- **Track Toggle Mechanics**: Pressing a button toggles the track between its assigned stations (e.g., K1 toggles AB). This affects the classification after the press but not before.
- **Connectivity Assessment**: Direct tracks override indirect paths in classification. Indirect connectivity is determined by the current map state before any toggle.
- **Initial State Analysis**: The current tracks include AB, AC, AD, AE, BC, BD, CD. These tracks define the connectivity state before any button press.

## Execution Checklist
- **Direct Track Check**: Confirm if the track between the inspection pair (AB for K1) exists in the current map.  
  - **Current Tracks**: AB is present → **Direct**.
- **Indirect Path Evaluation**: If no direct track exists, check for alternative routes.  
  - **Relevance**: AB is directly connected, so this step is not required.
- **Classification Decision**:  
  - **Direct**: Track exists between stations (AB is present).  
  - **Indirect**: No direct track but connected via other routes.  
  - **Disconnected**: No route exists.  

## Cautions
- **Toggle Effects**: The button press will remove the direct track (AB) after the press, but the classification before the press remains **direct**.
- **State Dependency**: The classification is based solely on the current track configuration before the button press. Future changes (e.g., toggling) are irrelevant to this analysis.
- **No Indirect Overlap**: Even if multiple indirect routes exist (e.g., A-E-B), the presence of a direct track (AB) ensures the classification remains **direct**.

Current observations and environment feedback always override this skill.