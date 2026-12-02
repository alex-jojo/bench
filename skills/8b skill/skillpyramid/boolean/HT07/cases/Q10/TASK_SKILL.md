# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions in a strict priority order (a > b > c > d > e > f) and applying the company's travel policy.

## Possible Strategies
1. Evaluate condition a (meeting starts before 09:00 on the day after check-in)
2. If a is false, evaluate condition b (train intercity leg)
3. If b is false, evaluate condition c (3 consecutive nights)
4. If c is false, evaluate condition d (arrival after 22:00)
5. If d is false, evaluate condition e (first visit)
6. If e is false, evaluate condition f (at least two people)
7. If all conditions are false, default to Qinglan Hotel

## Retrieved Lessons
- **Condition-evaluation-process**: Conditions must be evaluated in strict order (a > b > c > d > e > f).
- **HT-ht07-h06**: If condition b is true, select Songting Hotel.
- **HT-ht07-h14**: If condition b is true and is the first true condition, select Hechuan Hotel.
- **HT-ht07-h16**: If condition c is true, select Yunbo Hotel; if condition d is true, select Qinglan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 (true) → Select hotel mapped to condition a.
2. **If condition a is false**: Check condition b (train arrival) → False (coach, not train).
3. **If condition b is false**: Check condition c (3 consecutive nights) → True.
4. **If condition c is true**: Select Yunbo Hotel (based on HT-ht07-h16).
5. **If all conditions are false**: Default to Qinglan Hotel.

## Cautions
- **Condition a mapping**: No explicit hotel is defined for condition a in retrieved skills, but it is the first true condition here.
- **Train arrival ambiguity**: HT-ht07-h06 and HT-ht07-h14 conflict on condition b mapping, but the scenario specifies a coach, so condition b is false.
- **Default policy**: Qinglan Hotel is the default, but condition a being true overrides it.

Current observations and environment feedback always override this skill.