# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order, with condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true. 

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. If **d is true** and **a is also true**, **d overrides a**, and select **Hechuan Hotel**.
3. If **d is true** and is the first true condition (e.g., a is false), select **Hechuan Hotel**.
4. If **d is false**, evaluate the first true condition among a, b, c, e, f:
   - **a** → select **Songting Hotel**.
   - **b** → select **Songting Hotel**.
   - **c** → select **Qinglan Hotel**.
   - **e** → select **Hechuan Hotel**.
   - **f** → select **Hechuan Hotel**.
5. If all conditions are false, use the default (**Qinglan Hotel**).

## Retrieved Lessons
- **HechuanHotelSelector**: Prioritizes **d** over **a** when both are true.
- **HotelSelectionWithConditionPriority**: Ensures condition evaluation order (a → b → c → d → e → f).
- **HT-ht12-h01**: Confirms **a** (meeting at 08:59) selects **Songting Hotel** when true.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:59 (true).
- **Check condition b**: Arrived by train (true, but a is true so skip).
- **Check condition c**: 3 nights (true, but a is true so skip).
- **Check condition d**: Arrival at 21:59 (false).
- **Check condition e**: Not first visit (false).
- **Check condition f**: Only one person (false).

## Cautions
- **Condition a takes precedence** over b, c, e, f if true.
- **d overrides a** only when both are true.
- **Default** is **Qinglan Hotel** if all conditions are false.
- Always verify condition evaluation order and overrides.