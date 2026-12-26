# Hotel Selection Based on Company Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, which evaluates conditions in a specific order and maps the first true condition to a hotel.

## Possible Strategies
1. Parse the trip details to identify the six facts (a-f).
2. Evaluate conditions in the specified order (a → b → c → d → e → f).
3. Select the hotel corresponding to the first true condition.
4. If no conditions are true, apply the default hotel.

## Retrieved Lessons
- **HT-ht03-h12**: Hotel selection based on consecutive nights and late arrival (c AND d).
- **HT-ht03-h20**: Hotel selection based on train arrival (b) with consecutive nights (c) and late arrival (d).
- **condition-evaluation-for-hotel-selection**: Ordered condition evaluation framework ensuring a → b → c → d → e → f sequence.

## Execution Checklist
1. **Parse trip details**:
   - Confirm the lead guest's arrival method (train = b = true).
   - Verify the booking duration (3 nights = c = true).
   - Check arrival time (21:59 = d = false).
   - Confirm the meeting time (08:59 = a = true).
   - Check if this is the lead guest's first visit (e = false).
   - Confirm number of travelers (2 = f = true).

2. **Evaluate conditions in order**:
   - **Condition a**: Meeting starts before 09:00 (true). If true, select **Songting Hotel**.
   - If a is false, check **Condition b**: Train arrival (true). If true, select **Yunbo Hotel**.
   - If b is false, check **Condition c**: 3 consecutive nights (true). If true, select **Hechuan Hotel**.
   - If c is false, check **Condition d**: Arrival ≥22:00 (false).
   - If d is false, check **Condition e**: First visit (false).
   - If e is false, check **Condition f**: At least two travelers (true). If true, select **Qinglan Hotel**.
   - If all conditions are false, apply the **default hotel** (Qinglan Hotel).

3. **Select the hotel**:
   - In this case, **Condition a** is true (meeting at 08:59), so **Songting Hotel** is selected.

## Cautions
- Ensure conditions are evaluated **strictly in the order a → b → c → d → e → f**.
- Verify that **each of the six facts (a-f)** is used exactly once across the conditions.
- Confirm that the **default hotel** is only applied when **all conditions are false**.
- Do not assume hotel mappings; follow the **predefined condition-to-hotel mappings** from retrieved skills.

Current observations and environment feedback always override this skill.