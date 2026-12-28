# Color-Based Key-Driven Card Rearrangement Merged

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with the case BOTH_LEFT, given the initial queue and color-based rearrangement rules.

## Possible Strategies
1. Identify the key (K3: Red) and its target color.
2. Locate both Red cards in the queue.
3. Determine the position case (BOTH_LEFT) and apply the corresponding rule.
4. Execute the rearrangement and verify the result.

## Retrieved Lessons
- **K3 (Red) with BOTH_LEFT**: Swap the two Red cards within the left half (positions 1–3) to maintain their relative order while adhering to the case rule.
- **General Rule for BOTH_LEFT**: Move the target color cards to the right half or swap them within the left half, depending on the key's specific rule.

## Execution Checklist
1. **Identify Target Color**: K3 corresponds to Red.
2. **Locate Red Cards**: Positions 2 (R16) and 3 (R17) in the initial queue.
3. **Apply BOTH_LEFT Rule**: Swap the two Red cards within the left half (positions 2 and 3).
4. **Form Next State**: 
   - Original queue: [G78, R16, R17, B25, G73, B88]
   - After swapping positions 2 and 3: [G78, R17, R16, B25, G73, B88]

## Cautions
- The rule for BOTH_LEFT may vary depending on the key and case, but the same key and case always use the same rearrangement rule.
- Ensure the final state matches the expected configuration or success criteria.
- Current observations and environment feedback always override this skill.