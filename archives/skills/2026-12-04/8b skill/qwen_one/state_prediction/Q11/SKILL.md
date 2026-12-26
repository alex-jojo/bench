

```markdown
# Skill: Color-Specific Card Rearrangement via Positional Analysis

## Supported Rules
1. **Both in Same Half**: Press the key corresponding to the color to swap the two cards into the opposite half (e.g., left → right or right → left).
2. **Split Positions**: Press the key to move the left card to the right half and the right card to the left half, effectively swapping their halves.
3. **Unresolved Cases**: If the color's cards are in positions that do not fit the above (e.g., one in the middle), apply the "split" rule as a fallback.

## Applicability
- **Key Mapping**: K1 → Red (R), K2 → Green (G), K3 → Blue (B).
- **Positional Checks**: 
  - **Both_Left**: Positions 1-3.
  - **Both_Right**: Positions 4-6.
  - **Split**: One in 1-3, one in 4-6.

## Examples from Trajectories
- **H01**: Pressed K2 (G) when both Gs were in the right half (positions 4-5), moving them to the left (positions 3-4).
- **H02**: Pressed K2 (G) when both Gs were in the right half, moving them to the left.
- **H03**: Pressed K1 (R) when Rs were split (positions 3 and 5), moving the left R to the right and the right R to the left.

## Unresolved Cases
- **Middle Positions**: If a color's cards are in positions that straddle the middle (e.g., 3 and 4), the "split" rule is applied as a default.
- **Overlapping Moves**: Trajectories like H15 show complex interactions where multiple key presses are needed, but the core rule remains consistent.

## Notes
- Always check the current positions of the two cards for the target color before pressing.
- The same key and positional case (e.g., Both_Left) use the same rearrangement rule across all instances.
```