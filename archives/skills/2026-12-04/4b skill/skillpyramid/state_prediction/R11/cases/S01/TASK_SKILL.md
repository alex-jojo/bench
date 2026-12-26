# Track State Toggle for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) and classify the connectivity of the CD pair before the action.

## Possible Strategies
1. **Check current track state**: Confirm whether CD is present in the initial tracks.  
2. **Toggle the track**: Remove CD if it exists, or add it if it does not.  
3. **Classify connectivity**: Determine if CD is direct, indirect, or disconnected after the toggle.  

## Retrieved Lessons
- **"state-prediction-r11-h07"**: Classifies pairs as indirect if connected via intermediate stations (e.g., C-A-D).  
- **"track-toggle-by-inspection-pair"**: Toggles the track for the inspection pair (CD) based on its current presence.  

## Execution Checklist
1. **Check current state of CD**:  
   - Current tracks include CD (AB, AC, AD, AE, BD, CD, CE).  
   - CD is present → toggle it (remove CD).  

2. **Apply the toggle**:  
   - Remove CD from the track map.  
   - New tracks: AB, AC, AD, AE, BD, CE.  

3. **Classify CD pair**:  
   - CD is no longer directly connected.  
   - Check for indirect paths: C → A → D (via AC and AD).  
   - Classification: **Indirect** (connected via A).  

4. **Verify consistency**:  
   - Confirm the toggle action aligns with the inspection pair (CD).  
   - Ensure no unintended track modifications (e.g., adding AE instead of CD).  

## Cautions
- Button presses may occasionally affect non-pair tracks (e.g., AE in some steps), but the inspection pair (CD) should strictly toggle its own track.  
- Always verify the toggle action matches the inspection pair’s expected effect.  
- If the button’s effect deviates, re-evaluate the track state and connectivity.  

Current observations and environment feedback always override this skill.