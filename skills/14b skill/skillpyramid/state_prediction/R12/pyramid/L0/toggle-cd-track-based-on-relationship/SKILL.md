---
name: toggle-cd-track-based-on-relationship
description: |
  Toggle CD track presence based on pre-press relationship state
---

# Toggle CD Track Based on Relationship  

## Purpose  
Toggle the CD track between present and absent states based on the relationship classification (direct, indirect, disconnected) of stations C and D before the button press.  

## When to Use  
When the K2 button is pressed, and the task requires modifying the CD track based on the current connectivity state between C and D.  

## Inputs / Expected Context  
- Current track map state (presence/absence of CD track)  
- Relationship classification of stations C and D:  
  - **Direct**: CD track is present  
  - **Indirect**: C and D are connected via other stations  
  - **Disconnected**: No route exists between C and D  

## Workflow  
1. **Classify the relationship** between C and D before the button press:  
   - If CD is present → relationship is **direct**  
   - If CD is absent but C and D are connected via other stations → **indirect**  
   - If CD is absent and no route exists → **disconnected**  
2. **Toggle the CD track**:  
   - If relationship is **direct** → **remove** CD track  
   - If relationship is **indirect** or **disconnected** → **add** CD track  

## Verification  
Confirm that the CD track's presence/absence after the press matches the expected toggle based on the pre-press relationship classification.  

## Constraints / Guardrails  
- This skill only affects the **CD track** and does not modify other tracks.  
- Requires accurate classification of the relationship state between C and D.  
- Does not handle edge cases where multiple tracks are modified simultaneously.  

## Output  
Updated track map with the CD track toggled (added or removed) based on the pre-press relationship state between C and D.
