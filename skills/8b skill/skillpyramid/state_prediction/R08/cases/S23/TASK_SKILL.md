# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Verify Inspection Pair**: Confirm the button's assigned pair (K1: AB).  
2. **Check Track Presence**:  
   - The current track map includes AB (direct connection).  
3. **Pre-Press Relationship**:  
   - Since AB exists and no alternative routes are blocked, the relationship is **direct**.  
4. **Apply Toggle Operation**:  
   - Remove AB (as it exists).  
5. **Post-Press Track Map**:  
   - Tracks after removal: AC, AD, AE, BC, BD, BE, CE, DE.  

## Retrieved Lessons
- The inspection pair's track (AB) is toggled based on its presence.  
- Pre-press classification depends solely on the inspection pair's direct track state.  

## Execution Checklist
- Confirm AB exists in the current track map.  
- Classify pre-press relationship as **direct**.  
- Remove AB from the track map.  
- Validate remaining tracks (AC, AD, AE, BC, BD, BE, CE, DE) for connectivity.  

## Cautions
- Ensure no unintended edits to non-inspection-pair tracks.  
- The post-press relationship for AB becomes **indirect** due to alternative routes (e.g., A-C-B).  
Current observations and environment feedback always override this skill.