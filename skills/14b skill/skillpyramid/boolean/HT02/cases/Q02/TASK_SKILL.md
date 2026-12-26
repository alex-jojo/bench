# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions a→b→c→d→e→f in strict sequence, selecting the first true condition to map to a specific hotel.

## Possible Strategies
1. Evaluate conditions in the order a→b→c→d→e→f.
2. If condition **c** (three consecutive nights) is true, select **Qinglan Hotel** as per instance-specific rules.
3. If condition **d** (arrival at or after 22:00) is the first true condition, select **Yunbo Hotel**.
4. If condition **e** (first visit) is the first true condition, select **Songting Hotel**.
5. If no conditions are true, use the default hotel selection.

## Retrieved Lessons
- **ht-ht02-h17**: Selects Yunbo Hotel when condition **d** (arrival at or after 22:00) is the first true condition.
- **HT-ht02-h19**: Selects Qinglan Hotel when **c** (three consecutive nights) and **d** (arrival at or after 22:00) are both true, with **c** taking precedence in evaluation order.
- **core-condition-evaluation-logic**: Evaluates conditions in strict sequence **a→b→c→d→e→f**, stopping at the first true condition.

## Execution Checklist
1. Confirm the lead guest's arrival time is **22:00** on the check-in date (condition **d** is true).
2. Verify the booking includes **three consecutive nights** (condition **c** is true).
3. Check that **a** (meeting before 09:00) is false and **b** (intercity train) is false.
4. Since **c** is the first true condition in the sequence, map to **Qinglan Hotel** as per HT-ht02-h19.
5. Ensure evaluation order **a→b→c→d→e→f** is strictly followed.

## Cautions
- Always follow the strict evaluation sequence **a→b→c→d→e→f**; altering the order invalidates the logic.
- **Qinglan Hotel** is only selected when **c** is the first true condition (even if **d** is also true).
- If **d** were the first true condition, **Yunbo Hotel** would be selected instead.
- Do not assume hotel mappings for conditions not explicitly defined in retrieved skills.

Current observations and environment feedback always override this skill.