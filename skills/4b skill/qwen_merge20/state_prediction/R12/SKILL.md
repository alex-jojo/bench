

```markdown
# Skill: Button Press and Track Map Analysis for Instance R12

## Application Procedure
1. **Determine the pre-press relationship** for the inspection pair of the button being pressed (AB for K1, CD for K2, BE for K3).
2. **Classify the relationship** as **direct**, **indirect**, or **disconnected** based on the current track map before the press.
3. **Apply the corresponding edit** for the button based on the pre-press relationship:
   - **K1 (AB)**: Add AB if disconnected, remove AB if direct, add AB if indirect.
   - **K2 (CD)**: Remove CD if direct, add CD if disconnected.
   - **K3 (BE)**: Remove BE if direct, add a track connecting BE via another station (e.g., AD or BD) if indirect.

## Conditional Rules
### Button K1 (AB)
- **Direct**: Remove track AB.
- **Indirect**: Add track AB to create a direct connection.
- **Disconnected**: Add track AB to connect A and B directly.

### Button K2 (CD)
- **Direct**: Remove track CD.
- **Disconnected**: Add track CD to connect C and D directly.

### Button K3 (BE)
- **Direct**: Remove track BE.
- **Indirect**: Add a track that connects B and E via another station (e.g., AD or BD) to create a direct connection.

## Unresolved Cases
- **K3 (BE)**: When BE is **direct**, some sources suggest adding AD (e.g., H02, H19), conflicting with the majority rule of removing BE. This may indicate an untested exception or error in the trajectory.
- **K1 (AB)**: When the pair is **disconnected**, some sources suggest adding AE (e.g., H04, H18), while others suggest adding AB directly. This inconsistency may reflect context-dependent edits or untested rules.

## Notes
- The same button and relationship always select the same edit, but the target track may vary based on the network state.
- The rule for K3 when the pair is **indirect** is to add a track that connects BE via another station, but the exact target track (e.g., AD or BD) is not strictly defined in the provided data.
- The final state must be evaluated to determine if the goal is achieved within the action budget, as per the problem's scoring criteria.

## Example Scenario
**Button Press**: K3 (BE)  
**Pre-Press Relationship**: Direct (BE is present)  
**Edit**: Remove track BE.  
**Result**: If BE is removed, the relationship becomes disconnected or indirect based on the remaining tracks.

**Button Press**: K3 (BE)  
**Pre-Press Relationship**: Indirect (B connected to E via A-D-E)  
**Edit**: Add track BD to create a direct connection between B and D, indirectly connecting B to E.

```