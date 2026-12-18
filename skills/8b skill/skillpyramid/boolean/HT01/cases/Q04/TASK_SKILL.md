# Condition-Order Hotel Mapping with Priority Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on policy conditions a (early meeting), b (train arrival), c (consecutive nights), and a default fallback. Conditions are evaluated in order: a → b → c → default.

## Possible Strategies
1. Check if the first meeting starts strictly before 09:00 (condition a). If true, select Qinglan Hotel.
2. If condition a is false, check if the lead guest arrived via train (condition b). If true, select Yunbo Hotel.
3. If condition b is false, check if the booking covers three consecutive nights (condition c). If true, select Hechuan Hotel.
4. If all conditions a, b, c are false, use the default option (Qinglan Hotel).

## Retrieved Lessons
- **condition-order-hotel-mapping**: Maps conditions a/b/c to hotels in priority order with a default fallback. 
  - Condition a → Qinglan Hotel (confirmed by H05, H10)
  - Condition b → Yunbo Hotel (confirmed by H03, H16)
  - Condition c → Hechuan Hotel (confirmed by H15, H20)
  - Default → Qinglan Hotel (confirmed by H12, H14)

## Execution Checklist
- **Verify condition a**: Is the first meeting strictly before 09:00? (e.g., 08:59 is true, 09:00 is false)
- **Verify condition b**: Did the lead guest arrive via train (conventional or high-speed)? Ignore local transfers.
- **Verify condition c**: Is the booking for at least three consecutive nights?
- **Evaluate in order**: a → b → c → default. Select the hotel mapped to the first true condition.
- **Default selection**: If all conditions a, b, c are false, select Qinglan Hotel.

## Cautions
- Conditions must be evaluated in strict order: **a → b → c → default**.
- Ensure accurate interpretation of arrival times (e.g., 22:00 is condition d true, 21:59 is d false).
- The default selection is **Qinglan Hotel** unless overridden by a higher-priority condition.

Current observations and environment feedback always override this skill.