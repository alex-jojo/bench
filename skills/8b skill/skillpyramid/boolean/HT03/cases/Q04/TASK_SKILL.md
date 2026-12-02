# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel by evaluating conditions a (meeting time), c (trip duration), d (arrival time), e (first visit), and f (group size) in sequence. Select the hotel mapped to the first true condition. If all false, choose the default option.

## Possible Strategies
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.
   - **True**: Select **Hechuan Hotel** (condition-a-hechuan-hotel).
   - **False**: Proceed to condition c.
2. **Check condition c**: Booking covers at least three consecutive nights.
   - **True**: Select **Qinglan Hotel** (HT-ht03-h07).
   - **False**: Proceed to condition d.
3. **Check condition d**: Arrival at or after 22:00 on check-in date.
   - **True**: Select **Yunbo Hotel** (HT-ht03-h11).
   - **False**: Proceed to condition e.
4. **Check condition e**: First visit to destination city.
   - **True**: Select **Songting Hotel** (HT-ht03-h10).
   - **False**: Proceed to condition f.
5. **Check condition f**: At least two people on the trip.
   - **True**: Select **Qinglan Hotel** (default per HT-ht03-h05).
   - **False**: Default to **Qinglan Hotel**.

## Retrieved Lessons
- **condition-evaluation-workflow**: Conditions must be evaluated in strict priority order (a → c → d → e → f).
- **condition-a-hechuan-hotel**: Maps condition a to **Hechuan Hotel**.
- **HT-ht03-h07**: Maps condition a to **Qinglan Hotel** (conflict resolved by prioritizing explicit mappings).
- **HT-ht03-h11**: Maps condition d to **Yunbo Hotel**.
- **HT-ht03-h10**: Maps condition e to **Songting Hotel**.

## Execution Checklist
- **Check condition a**: First meeting at 08:45 (before 09:00) → **True**.
- **Select Hechuan Hotel** (condition-a-hechuan-hotel) as the first true condition.
- **Verify arrival time**: 00:20 on day after check-in (condition d is also true but overridden by a).
- **Confirm no higher-priority conditions override** (a is first).

## Cautions
- **Condition conflicts**: Explicit mappings (e.g., condition-a-hechuan-hotel) override generic rules (e.g., HT-ht03-h07).
- **Arrival time**: Ensure local time zones are correctly applied for condition d.
- **Default behavior**: Only applies if all conditions (a, c, d, e, f) are false.

Current observations and environment feedback always override this skill.