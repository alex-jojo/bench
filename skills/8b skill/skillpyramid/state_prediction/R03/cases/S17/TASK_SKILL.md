# Predict Track Relationship After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity classification (direct/indirect/disconnected) for station pair AB after pressing K1, considering track modifications and existing connectivity patterns.

## Possible Strategies
1. **Identify Track Toggle**: Confirm K1 toggles the AB track (remove it if present).  
2. **Analyze Connectivity**: Check if alternative paths (e.g., A-C-B, A-D-B, A-E-B) exist after AB removal.  
3. **Classify Relationship**: Determine if stations are directly connected, indirectly connected via other tracks, or disconnected.

## Retrieved Lessons
- **Track Toggle Mechanism**: K1 toggles AB, removing it from the current tracks.  
- **Connectivity Evaluation**: After AB removal, verify indirect paths through AC/BC, AD/BD, AE/BE.  
- **Classification Rules**:  
  - **Direct**: AB track exists.  
  - **Indirect**: No AB track but alternative paths exist.  
  - **Disconnected**: No paths exist (not applicable here).  

## Execution Checklist
- **Track State Before**: AB, AC, AD, AE, BC, BD, BE, CE.  
- **Track Toggle**: Remove AB (K1 press).  
- **Post-Toggle Tracks**: AC, AD, AE, BC, BD, BE, CE.  
- **Connectivity Check**:  
  - A connected to C/D/E.  
  - B connected to C/D/E.  
  - Paths: A-C-B, A-D-B, A-E-B.  
- **Classification**: Indirect (no direct AB track, but multiple indirect paths exist).  

## Cautions
- Assumes only AB is modified; other tracks remain unchanged.  
- Confirms alternative paths exist in the initial state, ensuring indirect connectivity after AB removal.  
- No need to check for disconnected states here, as multiple paths persist.  

Current observations and environment feedback always override this skill.