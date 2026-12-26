---
name: track-modification-relationship-pattern
description: |
  Abstract pattern for track modifications based on inspection pair relationships
---

# Track Modification Relationship Pattern

## Purpose
Define a general rule where button presses modify tracks based on the pre-press relationship state (direct/indirect/disconnected) of the assigned inspection pair.

## When to Use
Apply when a button press must modify the track map by evaluating the connectivity state of its inspection pair before execution.

## Inputs / Expected Context
- Current track map state  
- Inspection pair assigned to the button (e.g., AB, CD, BE)  
- Pre-press relationship classification of the inspection pair (direct/indirect/disconnected)  

## Workflow  
1. **Assess Relationship**: Determine if the inspection pair is directly connected (track exists), indirectly connected (path exists via other stations), or disconnected (no path).  
2. **Determine Action**:  
   - If **direct**: Remove a track connected to one of the inspection pair's stations.  
   - If **indirect/disconnected**: Add a track connected to one of the inspection pair's stations.  
3. **Execute Edit**: Modify the map by adding or removing a track based on the relationship state and current map configuration.  

## Verification  
- Confirm the edit aligns with the pre-press relationship state (e.g., direct → removal, indirect/disconnected → addition).  
- Ensure the modified track is relevant to the inspection pair's stations or their neighbors.  

## Constraints / Guardrails  
- Exact track to modify depends on the current map state and may vary between instances.  
- Relationship must be evaluated before the button press to determine the action type.  
- Does not specify which track to modify, relying on lower-level skills to implement context-specific rules.  

## Output  
A track map updated by adding or removing a track, with the modification type (add/remove) determined by the inspection pair's pre-press relationship state.
