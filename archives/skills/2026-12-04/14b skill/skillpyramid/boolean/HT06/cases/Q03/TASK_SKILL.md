# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy, using conditions involving arrival time, travel method, and stay duration.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) to determine hotel selection, with fallback to Qinglan Hotel if all conditions fail. The conditions are structured to use each of the six facts exactly once.

## Retrieved Lessons
- HT-ht06-h11: Select Yunbo Hotel if the lead guest arrives after 22:00 (d), takes a train (b), and has a three-night stay (c).
- HT-ht06-h17: Select Qinglan Hotel if the lead guest's final intercity leg is a train (b) and the party includes ≥2 people (f).
- HT-ht06-h03: Default fallback to Qinglan Hotel when all conditions are false.

## Execution Checklist
1. **Evaluate Condition 1**: Check if the first meeting starts strictly before 09:00 (a = true). If true, select Songting Hotel.
2. **Evaluate Condition 2**: Check if the lead guest arrives by train (b = true), arrives after 22:00 (d = true), and has ≥3 consecutive nights (c = true). If true, select Yunbo Hotel.
3. **Evaluate Condition 3**: Check if the lead guest is visiting for the first time (e = true) and is traveling with ≥2 people (f = true). If true, select Hechuan Hotel.
4. **Default Fallback**: If all conditions are false, select Qinglan Hotel.

## Cautions
- Ensure accurate interpretation of arrival time (d), travel method (b), and stay duration (c).
- The lead guest is traveling alone (f = false) in this case, which affects Condition 3.
- The first true condition determines the hotel; higher-priority conditions override lower ones.

Current observations and environment feedback always override this skill.