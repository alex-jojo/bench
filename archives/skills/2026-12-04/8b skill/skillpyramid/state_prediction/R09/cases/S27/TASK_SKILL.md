# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity of an inspection pair based on the pre-press state.

## Possible Strategies
1. **Identify the track assigned to the button** (e.g., K1 → AB).  
2. **Check the current presence** of the track in the initial state.  
3. **Toggle the track** (remove if present, add if absent).  
4. **Classify the inspection pair's connectivity** before the press using pre-press track data.  

## Retrieved Lessons
- The track assigned to the button (AB for K1) is toggled.  
- Connectivity classification (direct/indirect/disconnected) is determined strictly from the **pre-press state**, not post-press outcomes.  
- Indirect connections require alternative paths (e.g., A-B via A-D-B).  

## Execution Checklist
- **Verify initial tracks**: Confirm AB is present in the current state.  
- **Toggle AB**: Remove AB since it exists.  
- **Classify AB pre-press**:  
  - **Direct**: AB has a direct track (confirmed).  
  - **Indirect**: No alternative paths exist between A and B in the pre-press state.  
  - **Disconnected**: Not applicable.  

## Cautions
- The classification depends solely on the **pre-press state**, not the post-press map.  
- Ensure the toggle action only affects the assigned track (AB).  
- Do not assume other tracks change unless explicitly stated.  

Current observations and environment feedback always override this skill.