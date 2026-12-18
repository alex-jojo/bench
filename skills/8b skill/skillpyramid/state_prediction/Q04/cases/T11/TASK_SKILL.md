# Predict K2 Rearrangement in BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (inspection color G) when both cards of the target color are in the left half (positions 1–3).

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Apply the rearrangement rule for K2 in BOTH_LEFT case, which swaps the positions of the two G cards in the left half.
3. Generate the new queue state based on the rule.

## Retrieved Lessons
- **K2 in BOTH_LEFT**: While not explicitly defined in retrieved skills, the pattern from K3 (B) in BOTH_LEFT (swapping positions) suggests a similar rule applies for G.
- **Split Case Handling**: The move-right-card-to-left-half-in-split-cases skill provides a framework for relocating cards, but this case requires a direct swap rather than relocation.

## Execution Checklist
- **Input**: Current queue: ["G22", "R87", "G53", "R30", "B3", "B6"]
- **Step 1**: Confirm both G cards are in positions 1–3 (positions 1 and 3).
- **Step 2**: Swap the G cards in positions 1 and 3.
- **Step 3**: Output the new queue: ["G53", "R87", "G22", "R30", "B3", "B6"]

## Cautions
- Assumes the rule for K2 in BOTH_LEFT is a direct swap, inferred from K3's behavior.
- No direct command available in the action space; this is a predictive model.
- Valid only for the given case; other cases require different rules.

Current observations and environment feedback always override this skill.