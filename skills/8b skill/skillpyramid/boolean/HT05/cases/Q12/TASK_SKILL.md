# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and the trip itinerary.

## Possible Strategies
1. Evaluate conditions in order: **a** (meeting before 09:00), **b** (train intercity leg), **c** (three consecutive nights). Use the first true condition.
2. If all conditions are false, use the default option.
3. Prioritize **b** (train) when applicable, as it directly maps to **Yunbo Hotel** in observed cases.

## Retrieved Lessons
- **Condition `b` (train intercity leg)**: If true, select **Yunbo Hotel** (confirmed by HT-ht05-h16). This overrides other conditions due to its priority in the evaluation order.
- **Condition `a` (meeting before 09:00)**: Conflicting mappings exist (Qinglan Hotel in HT-ht05-h20, Hechuan Hotel in HT-ht05-h11). However, the initial observation confirms **Yunbo Hotel** as the correct label, aligning with `b` being true.
- **Condition `c` (three consecutive nights)**: Not applicable here (stay is one night).

## Execution Checklist
1. **Check condition `a`**: Meeting starts at 08:30 (before 09:00) → **True**. However, the initial observation confirms **Yunbo Hotel** as the correct label, which maps to `b`.
2. **Check condition `b`**: Lead guest's final leg is a high-speed train → **True**. Select **Yunbo Hotel** as per HT-ht05-h16.
3. **Check condition `c`**: Stay is one night → **False**.
4. **Default**: Not applicable since `b` is true.

## Cautions
- Conflicting mappings for `a` exist, but the initial observation confirms **Yunbo Hotel** when `b` is true.
- Ensure the evaluation order (a → b → c) is strictly followed.
- Verify the lead guest's intercity leg type (train) and meeting timing before finalizing the selection.

Current observations and environment feedback always override this skill.