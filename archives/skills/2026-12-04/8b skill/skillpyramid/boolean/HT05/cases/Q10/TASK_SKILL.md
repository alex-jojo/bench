# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel required by the company's travel policy based on trip conditions and predefined rules.

## Possible Strategies
1. Evaluate conditions in order: **a** (meeting before 09:00), **b** (train intercity leg), **c** (three consecutive nights).
2. If **a** is true, select **Qinglan Hotel** (confirmed by HT-ht05-h02 and HT-ht05-h20).
3. If **b** is true (train as final leg), select **Yunbo Hotel** (confirmed by HT-ht05-h16).
4. If **c** is true (three consecutive nights), select **Hechuan Hotel** (confirmed by HT-ht05-h05).
5. If all conditions are false, use the default (untested scenario).

## Retrieved Lessons
- **HT-ht05-h16**: Train intercity leg (**b = true**) directly maps to **Yunbo Hotel**. This is the most relevant rule here, as the lead guest's route is a high-speed train.
- **HT-ht05-h02**: Meetings before 09:00 (**a = true**) map to **Qinglan Hotel**, but this is irrelevant here since the meeting is at 14:00.
- **HT-ht05-h05**: Train intercity leg (**b = true**) also maps to **Hechuan Hotel**, but this conflicts with HT-ht05-h16. Prioritize HT-ht05-h16 due to higher relevance and explicit confirmation in the initial observation.

## Execution Checklist
- **Check condition a**: Meeting at 14:00 (after 09:00) → **a = false**.
- **Check condition b**: High-speed train as final leg → **b = true** (select **Yunbo Hotel**).
- **Check condition c**: Trip covers one night → **c = false**.
- **Default**: Not applicable since **b** is true.
- **Final selection**: **Yunbo Hotel** (confirmed by HT-ht05-h16).

## Cautions
- Conflicting rules for **b** (Yunbo vs. Hechuan) exist, but HT-ht05-h16 has higher relevance and explicit confirmation in the initial observation.
- Arrival time (20:40) and first visit (**e = true**) do not override **b** in this case.
- Always verify the lead guest's intercity leg type (train vs. other) to apply the correct rule.

Current observations and environment feedback always override this skill.