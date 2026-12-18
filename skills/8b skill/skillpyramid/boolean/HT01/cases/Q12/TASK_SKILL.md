# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on trip conditions and company policy when multiple hotels are available.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in priority order. If none apply, use the default option.

## Retrieved Lessons
- **condition-order-hotel-mapping**: Conditions are evaluated in order: a → b → c → default. Each condition maps to a specific hotel:
  - a (meeting before 09:00) → Qinglan Hotel
  - b (train arrival) → Yunbo Hotel
  - c (three consecutive nights) → Hechuan Hotel
  - Default → Qinglan Hotel

## Execution Checklist
1. **Check meeting time (a)**: Is the first meeting strictly before 09:00?  
   - The meeting is at 14:00 → **False**.
2. **Analyze intercity transport (b)**: Is the lead guest's final intercity leg a train?  
   - High-speed train followed by metro → **True** (ignore local transfers).
3. **Verify stay duration (c)**: Is the booking for at least three consecutive nights?  
   - Request covers one night → **False**.
4. **Apply default**: If all conditions are false, select Qinglan Hotel.  
   - Since b is true, skip default.

## Cautions
- Conditions must be evaluated in the fixed order: **a → b → c → default**.
- The default selection is **Qinglan Hotel** unless overridden by a higher-priority condition.
- Ensure accurate time/transport analysis for conditions a and b.

Current observations and environment feedback always override this skill.