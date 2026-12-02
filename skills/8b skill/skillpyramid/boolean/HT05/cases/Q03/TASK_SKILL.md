# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel required by the company's travel policy based on trip itinerary conditions.

## Possible Strategies
1. Evaluate conditions a, b, and c in order of priority.
2. Apply the first true condition's hotel selection rule.
3. Validate against retrieved skill patterns and resolve conflicts using relevance scores.

## Retrieved Lessons
- **Condition `a` (meeting before 09:00)**: 
  - HT-ht05-h02 and HT-ht05-h20 (higher keyword scores) map to **Qinglan Hotel**.
  - HT-ht05-h11 (lower keyword score) maps to **Hechuan Hotel**.
- **Condition `b` (train arrival)**: 
  - HT-ht05-h05 maps to **Hechuan Hotel**.
  - HT-ht05-h16 maps to **Yunbo Hotel**.
- **Condition `c` (three consecutive nights)**: Not directly mapped in retrieved skills but may influence defaults.

## Execution Checklist
1. **Check condition `a`**: Meeting starts at 08:59 (before 09:00) → **True**.
2. **Check condition `b`**: Lead guest arrives by conventional passenger train → **True**.
3. **Check condition `c`**: Booking covers 3 consecutive nights → **True**.
4. **Apply first true condition (`a`)**: 
   - HT-ht05-h02 and HT-ht05-h20 (higher relevance) prioritize **Qinglan Hotel** over conflicting HT-ht05-h11.
5. **Verify no overriding conditions**: No other conditions override `a` due to evaluation order.
6. **Final selection**: **Qinglan Hotel**.

## Cautions
- **Conflicting patterns for `a`**: Prioritize HT-ht05-h02 and HT-ht05-h20 due to higher keyword scores.
- **Condition order precedence**: `a` overrides `b` and `c` even if both are true.
- **Exclude Songting Hotel** for `a` (HT-ht05-h06).
- **Default fallback**: Only use if all conditions are false.

Current observations and environment feedback always override this skill.