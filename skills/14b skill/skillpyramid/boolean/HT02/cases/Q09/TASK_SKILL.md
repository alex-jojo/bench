# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in strict order to select the correct contract hotel from four options, following company policy rules.

## Possible Strategies
1. Parse trip details to identify condition status (a-f)
2. Evaluate conditions in strict sequence (a→b→c→d→e→f)
3. Select hotel based on the first true condition or default mapping

## Retrieved Lessons
- **ht-ht02-h17**: Yunbo Hotel is selected when condition d (arrival ≥22:00) is the first true condition
- **HT-ht02-h19**: Qinglan Hotel is selected when conditions c (3+ nights) and d (arrival ≥22:00) are true, with no higher-priority conditions
- **core-condition-evaluation-logic**: Conditions must be evaluated in strict sequence (a→b→c→d→e→f)

## Execution Checklist
1. Confirm condition status:
   - a: Meeting starts before 09:00 on day after check-in (false in this case)
   - b: Intercity train as final leg (false - coach used)
   - c: ≥3 consecutive nights (true)
   - d: Arrival ≥22:00 on check-in date (true)
   - e: First visit to city (false)
   - f: ≥2 travelers (true)
2. Evaluate conditions in strict order:
   - a is false → check b
   - b is false → check c
   - c is true → stop evaluation
3. Map condition c to hotel selection:
   - Based on HT-ht02-h19, when c is true and a/b are false, Qinglan Hotel is selected

## Cautions
- Must strictly follow condition evaluation order (a→b→c→d→e→f)
- Arrival time cutoffs (22:00) and meeting time cutoffs (09:00) are strict
- Intercity coach arrival (b=false) vs train arrival (b=true) distinction is critical
- If condition c is true, evaluation stops and hotel is selected based on c's mapping

Current observations and environment feedback always override this skill.