# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection based on travel policy rules using ordered condition evaluation

## Possible Strategies
Evaluate conditions a → d → e in sequence, selecting the first matching hotel. If none match, apply default selection.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Evaluates conditions for hotel selection based on trip attributes
- HT-ht11-h17: Handles cases with early meetings and arrival times
- HT-ht11-h05: Considers guest visit history in selection logic

## Execution Checklist
1. Parse trip facts:
   - Check meeting time against condition a (strictly before 09:00)
   - Check arrival time against condition d (≥22:00 on check-in date)
   - Check guest visit history against condition e (first visit)

2. Evaluate conditions in order:
   - If condition a is true (meeting before 09:00), select Yunbo Hotel
   - If condition d is true (arrival after 22:00), select Hechuan Hotel
   - If condition e is true (first visit), select Hechuan Hotel
   - If none apply, default to Songting Hotel

3. Verify:
   - Conditions evaluated in correct sequence (a → d → e)
   - No conditions skipped or reordered
   - Hotel mappings align with observed patterns (a→Yunbo, d→Hechuan, e→Hechuan)

## Cautions
- Requires accurate parsing of time formats (24-hour clock)
- Assumes fixed condition-to-hotel mapping (a→Yunbo, d→Hechuan, e→Hechuan)
- Default selection (Songting Hotel) may vary based on unobserved policy rules
- Does not account for conditions b, c, or f which are false in this case

Current observations and environment feedback always override this skill.