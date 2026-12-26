# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply company travel policy conditions to select the correct contract hotel from four available options.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) in sequence. Each condition combines 2-3 facts, with all six facts used exactly once across the three conditions. The first true condition determines the hotel, with Qinglan Hotel as the default if all conditions are false.

## Retrieved Lessons
- **HT-ht12-h10**: When condition a (early meeting) is true, Hechuan Hotel is excluded.
- **HT-ht12-h12**: Condition a (early meeting) maps to Songting Hotel.
- **HT-ht12-h14**: Conditions c (3-night stay), d (late arrival), and e (first visit) are used in hotel selection.
- **HT-ht12-h18**: If the first true condition is a, c, or d, Qinglan Hotel is selected.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. In this case, the meeting starts at 08:30 (true).
2. **If condition a is true**, map to Songting Hotel (HT-ht12-h12), but ensure Hechuan Hotel is excluded (HT-ht12-h10).
3. **If condition a is false**, evaluate condition b (train arrival) AND e (first visit). Here, b is true (train), e is true (first visit), but condition a is true first.
4. **If no conditions are true**, use Qinglan Hotel as the default.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- The default hotel (Qinglan) is only used when all conditions are false.
- Conflict resolution: When condition a is true, Songting Hotel is selected (HT-ht12-h12) despite HT-ht12-h18 suggesting Qinglan. Follow the explicit mapping from HT-ht12-h12.

Current observations and environment feedback always override this skill.