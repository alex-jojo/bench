# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel label (Songting, Yunbo, Hechuan, or Qinglan) based on the company's travel policy by evaluating conditions a-f in order.

## Possible Strategies
1. Evaluate conditions a-f in priority order (a→b→c→d→e→f).
2. Use the first true condition's mapped hotel.
3. If all conditions are false, use the default hotel label.
4. Apply instance-specific mappings (e.g., condition c → Songting Hotel, condition b → Yunbo Hotel).

## Retrieved Lessons
- **standardized-condition-evaluation**: Evaluate conditions a→b→c→d→e→f sequentially, stopping at the first true condition.
- **HT-ht12-h15**: Condition c (3+ nights) maps to Songting Hotel.
- **HT-ht12-h14**: Exclude Qinglan Hotel when d (late arrival) and e (first visit) are both true.
- **HT-ht12-h13**: Condition b (train arrival) maps to Yunbo Hotel when a is false.

## Execution Checklist
1. **Parse Conditions**:
   - a: Meeting starts before 09:00 (true if 08:59, false if 09:00+).
   - b: Lead guest arrives by train (true for conventional passenger train).
   - c: Booking covers 3+ consecutive nights (true for 3 nights).
   - d: Arrival ≥22:00 on check-in date (false for 21:59).
   - e: First visit to destination (false for prior visit).
   - f: At least two people (false for solo traveler).

2. **Evaluate Conditions**:
   - a is true (meeting at 08:59) → hotel mapped to a is selected.
   - If a is false, check b (train arrival = true) → mapped to Yunbo Hotel (HT-ht12-h13).
   - If b is false, check c (3 nights = true) → mapped to Songting Hotel (HT-ht12-h15).

3. **Apply Mappings**:
   - a is true → use hotel mapped to a (not explicitly defined in this instance).
   - If a is false, use b→Yunbo Hotel or c→Songting Hotel.

4. **Default Hotel**:
   - Only used if all conditions are false (not applicable here).

## Cautions
- Ensure arrival time comparisons use local time (21:59 is before 22:00 → d = false).
- Verify condition b (train arrival) is true for conventional passenger train.
- Confirm three-night booking for condition c.
- Default hotel selection requires explicit mapping rules (not used here).

Current observations and environment feedback always override this skill.