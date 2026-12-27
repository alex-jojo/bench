# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order, with condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true, while preserving condition evaluation order and other rules from source skills.

## Possible Strategies
Evaluate conditions a, b, c, d, e, f in order. If condition d is true and overrides a, select Hechuan Hotel. Otherwise, use the first true condition among a, b, c, e, f. If all are false, use the default.

## Retrieved Lessons
- **HechuanHotelSelector**: Prioritizes condition d (arrival after 22:00) over condition a (meeting before 09:00) when both are true.
- **HotelSelectionWithConditionPriority**: Evaluates conditions in strict order (a → b → c → d → e → f) with explicit override rules.
- **HotelSelectionWithConditionHierarchy**: Ensures condition evaluation order aligns with task constraints and overrides are applied correctly.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00? (False in this case)
2. **Check condition b**: Train arrival? (False, as arrival is by coach)
3. **Check condition c**: Booking covers at least three nights? (True)
4. **Check condition d**: Arrival after 22:00? (True, arrival at 22:00)
5. **Check condition e**: First visit? (False, lead guest has visited before)
6. **Check condition f**: At least two travelers? (True)

**Decision Logic**:
- If **d is true** and is the first true condition (e.g., a is false), select **Hechuan Hotel**.
- If **d is true** and overrides a (both true), select **Hechuan Hotel**.
- If **d is false**, evaluate the first true condition among a, b, c, e, f:
  - **a** → Songting Hotel
  - **b** → Songting Hotel
  - **c** → Qinglan Hotel
  - **e** → Hechuan Hotel
  - **f** → Hechuan Hotel
- If all conditions are false, use the default (**Qinglan Hotel**).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Condition d (arrival after 22:00) is not part of the three conditions (a, b, c) but may influence the selection if true.
- Default (**Qinglan Hotel**) is only used when all three conditions (a, b, c) are false.
- Ensure condition evaluation order aligns with task constraints and override rules.