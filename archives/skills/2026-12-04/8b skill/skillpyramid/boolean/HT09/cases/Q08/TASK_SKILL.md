# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on condition evaluation logic for business trip itineraries, prioritizing conditions a → b → c and applying default logic if necessary.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (intercity transport), and c (nights) in order.
2. Use condition-specific mappings for train arrivals (b), early meetings (a), and extended stays (c).
3. Apply default logic if all conditions fail, prioritizing late arrivals (d) and first-time visitors (e).

## Retrieved Lessons
- **Condition d (arrival ≥22:00)** triggers Songting Hotel selection (ht-ht09-h05).
- **Condition b (train arrival)** requires train-specific mapping (ht-ht09-h09).
- **Condition a (early meeting)** selects Yunbo Hotel (ht-ht09-h17).
- **Condition c (three nights)** prioritizes extended stay options (ht-ht09-h12).

## Execution Checklist
1. **Check condition a**: Meeting at 14:00 → **false** (after 09:00).
2. **Check condition b**: High-speed train arrival → **true** (train qualifies for b).
3. **Check condition c**: One night → **false** (requires three nights).
4. **Condition d**: Arrival at 00:20 (day after check-in) → **true** (after 22:00 cutoff).
5. **Fact e**: Lead guest has visited before → **false** (not first visit).
6. **Fact f**: Only one traveler → **false** (no group).

## Cautions
- Condition **b** (train arrival) takes precedence over **d** (arrival time) due to evaluation order.
- **Condition d** (arrival ≥22:00) overrides default logic if applicable.
- **Train-specific mapping** (ht-ht09-h09) applies to condition b, but no direct hotel mapping exists for b alone.
- **Default logic** is only applied if all conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.