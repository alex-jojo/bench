# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the station pair AB before the press as direct, indirect, or disconnected.

## Possible Strategies
1. Identify the effect of pressing K1 on the track map.  
2. Update the track map by removing/adding the track between A and B.  
3. Classify AB based on connectivity before the press.  

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K1 toggles the track between A and B. If present, it is removed; if absent, it is added.  
- **Connectivity Classification**: Stations are classified as direct (direct track), indirect (connected via intermediaries), or disconnected (no route).  
- **Button Consistency**: The same button (K1) always applies the same edit (toggle AB track).  

## Execution Checklist
1. **Current Track State**: AB is present in the initial map.  
2. **Button Effect**: Pressing K1 removes AB (since it is present).  
3. **Updated Track Map**: Remove AB from the initial tracks.  
4. **Classification Before Press**: AB is directly connected (present track).  

## Cautions
- Button effects depend on the current track state.  
- Verify track changes and connectivity after each press.  
- The classification is based on the state **before** the press.  

Current observations and environment feedback always override this skill.