

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (G)**: 
  - **BOTH_LEFT**: Move both G cards to the right half (positions 4-6).
  - **BOTH_RIGHT**: Move both G cards to the left half (positions 1-3).
  - **SPLIT**: Move the left G card to the left half and the right G card to the right half.
- **K2 (R)**: 
  - **BOTH_LEFT**: Move both R cards to the right half.
  - **BOTH_RIGHT**: Move both R cards to the left half.
  - **SPLIT**: Move the left R card to the left half and the right R card to the right half.
- **K3 (B)**: 
  - **BOTH_LEFT**: Move both B cards to the right half.
  - **BOTH_RIGHT**: Move both B cards to the left half.
  - **SPLIT**: Move the left B card to the left half and the right B card to the right half.

## Applicability
- **K1 (G)**: 
  - **Trajectory H01**: Both G cards in the right half (positions 4,6) → moved to the left half (positions 1,6) after two presses.
  - **Trajectory H04**: Split G cards (positions 2,5) → moved to left half (positions 2,3).
- **K2 (R)**: 
  - **Trajectory H02**: Split R cards (positions 1,3) → moved to left half (positions 1,3) after pressing K2.
- **K3 (B)**: 
  - **Trajectory H06**: Both B cards in the left half (positions 1,3) → moved to the right half (positions 3,5) after pressing K3.

## Unresolved Cases
- **K1 (G)**: In **Trajectory H09**, pressing K1 on split G cards (positions 2,3) resulted in G cards at positions 2,6, which contradicts the expected split-to-left rule. This may indicate an alternative rule or an exception.
- **K2 (R)**: In **Trajectory H10**, pressing K2 on split R cards (positions 1,3) resulted in R cards at positions 1,3, suggesting no change, which may indicate a different rule or an error in observation.

## Notes
- The rules are derived from observed transformations in trajectories where the key's color cards were in specific positions before and after the press.
- Unresolved cases may require further analysis with additional data or clarification on the exact behavior of the key presses.
```