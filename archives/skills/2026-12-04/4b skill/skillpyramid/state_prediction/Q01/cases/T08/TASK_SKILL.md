# Color-Specific Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Color-based queue manipulation using key presses to rearrange color pairs based on their initial positions.

## Possible Strategies
1. Identify the two cards of the color assigned to the pressed key (K2 = B).
2. Determine their positional relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the appropriate rearrangement rule based on the case and key.

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: Use position-based swapping for color pairs.
- **state-prediction-q01-h12**: Pressing a key swaps the two cards of the assigned color regardless of position.
- **state-prediction-q01-h08**: For BOTH_LEFT, cards are left unchanged; for BOTH_RIGHT, cards are left unchanged; for SPLIT, cards are swapped between halves.

## Execution Checklist
1. **Identify target color**: K2 → Blue (B).
2. **Locate both B cards**: B76 (pos 1), B63 (pos 2).
3. **Determine case**: BOTH_LEFT (both in positions 1–3).
4. **Apply rule**: Swap cards if case is BOTH_LEFT (per framework) or leave as is (per state-prediction-q01-h08). 
   - **Conflict resolution**: Framework's subgoals prioritize swapping for BOTH_LEFT, but state-prediction-q01-h08 suggests leaving as is. 
   - **Final decision**: Follow framework's general rule of swapping for BOTH_LEFT.
5. **Swap cards**: B63 ↔ B76.

## Cautions
- Rearrangement rules depend on card positions relative to the key's case.
- Conflicting rules (e.g., framework vs. specific trajectory) require prioritizing general frameworks over isolated examples.
- Always verify the final queue state against the observed environment feedback.

Current observations and environment feedback always override this skill.