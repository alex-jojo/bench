# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the evaluation of conditions a, b, c, d, e, f in sequence, using the first true condition's mapping. If all conditions are false, the default hotel is selected.

## Possible Strategies
1. Parse trip details to determine the truth values of conditions a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival at or after 22:00), e (first visit), and f (at least two people).
2. Evaluate conditions in the order a → b → c → d → e → f.
3. Map the first true condition to its corresponding hotel:
   - **Condition a**: Hechuan Hotel (meeting before 09:00).
   - **Condition b**: Yunbo Hotel (train arrival).
   - **Condition c**: Songting Hotel (three consecutive nights).
   - **Condition d**: Qinglan Hotel (arrival at or after 22:00).
   - **Condition e**: Hechuan Hotel (first visit).
   - **Condition f**: Yunbo Hotel (at least two people).
4. If all conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, select Hechuan Hotel (from `ht-ht05-h11`).
- **Condition b (train arrival)**: If true, select Yunbo Hotel (from `HT-ht05-h16` and `ht-ht05-h12`).
- **Condition-evaluation-process**: Conditions are evaluated sequentially, with the first true condition determining the outcome (from `condition-evaluation-process`).

## Execution Checklist
- **Check condition a**: The first meeting is at 08:45, which is strictly before 09:00 → **True**.
- **Check condition b**: The lead guest arrives via flight, not train → **False**.
- **Check condition c**: The trip covers only one night → **False**.
- **Check condition d**: Arrival is at 20:40, which is before 22:00 → **False**.
- **Check condition e**: The lead guest has visited before → **False**.
- **Check condition f**: Only one person is traveling → **False**.
- **Map the first true condition (a)**: Select **Hechuan Hotel**.

## Cautions
- Ensure accurate parsing of trip details to determine condition truth values.
- Conditions are evaluated in strict order (a → b → c → d → e → f). Earlier conditions override later ones.
- The default hotel (Qinglan Hotel) is only used if all conditions are false.
Current observations and environment feedback always override this skill.