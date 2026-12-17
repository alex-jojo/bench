

```markdown
# Track Map Edit Skill

## Rules
- **K1 (AB)**: 
  - **Direct**: Remove AB
  - **Indirect/Disconnected**: Add AB
- **K2 (CD)**: 
  - **Direct**: Remove CD
  - **Indirect/Disconnected**: Add CD
- **K3 (BE)**: 
  - **Direct**: Remove BE
  - **Indirect/Disconnected**: Add BE

## Applicability
- **Direct**: Track exists between stations (e.g., AB in before-state tracks)
- **Indirect**: No direct track, but a path exists via other stations (e.g., A-C-B for AB)
- **Disconnected**: No path exists (e.g., no AB or indirect routes)

## Unresolved Cases
- **H12** and **H13** steps show contradictions where expected edits (adding tracks) are not reflected in after-states. This may indicate edge cases or errors in recorded trajectories, requiring further validation.

## Skill Summary
For any button press, determine the pre-press relationship (direct/indirect/disconnected) between the inspection pair. Apply the edit (add/remove) based on the rule table. This skill leverages observed patterns across trajectories, assuming toggling of the inspection pair's track.
```