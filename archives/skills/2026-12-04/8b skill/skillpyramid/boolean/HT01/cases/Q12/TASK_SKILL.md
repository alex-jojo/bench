# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting time), b (train arrival), c (stay duration), d (arrival time cutoff), e (first visit), and f (group size) in priority order. If all are false, use the default hotel.

## Possible Strategies
1. **Check condition a**: The first meeting is at 14:00, which is after 09:00 → **false**.
2. **Check condition b**: Lead guest arrives via high-speed train (final intercity leg) → **true**. Select **Qinglan Hotel** (as per retrieved skills).
3. **Check condition c**: Trip covers one night → **false**.
4. **Check condition d**: Arrival at 20:40 (before 22:00) → **false**.
5. **Check condition e**: First visit → **true**, but condition b already applies.
6. **Check condition f**: 3 travelers → **true**, but condition b already applies.

## Execution Checklist
- **Condition a**: Confirm meeting time (14:00) is after 09:00 → false.
- **Condition b**: Verify train arrival (high-speed train) → true. Select **Qinglan Hotel**.
- **Conditions c–f**: These are false or irrelevant due to earlier true conditions.
- **Default**: Not needed since condition b is true.

## Cautions
- Strictly prioritize conditions in order (a > b > c > d). Do not skip steps.
- Ensure accurate parsing of arrival times (e.g., 20:40 vs. 22:00 cutoff).
- Train arrival (b) overrides lower-priority conditions like e or f.

Current observations and environment feedback always override this skill.