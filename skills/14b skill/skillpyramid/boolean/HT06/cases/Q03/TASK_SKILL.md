# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on a company's travel policy, which evaluates trip metadata against ordered conditions.

## Possible Strategies
Evaluate trip metadata against three ordered conditions (a-f) in sequence. Apply the first true condition's corresponding hotel. If no conditions are true, apply the default hotel.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order (a → b → c → d → e → f). Each condition is a boolean expression derived from trip metadata.
- **HT-ht06-h02**: When a (meeting before 09:00) is true, b (train arrival) is true, and c (≥3 nights) is true, **Qinglan Hotel** is selected.
- **HT-ht06-h03**: When a (meeting before 09:00) and e (first visit) are both true, **Songting Hotel** is selected.
- **HT-ht06-h08**: If a is true but the submitted label is incorrect, **Songting Hotel** may not be the correct choice in that context.

## Execution Checklist
1. **Parse trip metadata**:
   - Check if the meeting starts before 09:00 on the morning after check-in (a).
   - Confirm the lead guest's final intercity leg is a train (b).
   - Verify the booking covers ≥3 consecutive nights (c).
   - Compare arrival time to 22:00 on check-in date (d).
   - Determine if this is the lead guest's first visit (e).
   - Check if ≥2 people are traveling (f).

2. **Evaluate conditions in order**:
   - **Condition 1**: a AND e (meeting before 09:00 AND first visit). If true, select **Songting Hotel**.
   - **Condition 2**: b AND c (train arrival AND ≥3 nights). If true, select **Qinglan Hotel**.
   - **Condition 3**: d AND f (arrival after 22:00 AND ≥2 travelers). If true, select **Hechuan Hotel**.

3. **Default selection**:
   - If none of the above conditions are true, select **Yunbo Hotel**.

4. **Validation**:
   - Ensure conditions are evaluated in strict priority order (a → b → c → d → e → f).
   - Confirm arrival time cutoffs (22:00) are correctly interpreted.
   - Verify that "first visit" and "intercity train" are properly mapped to conditions.

## Cautions
- Ensure conditions are evaluated in the exact specified order.
- Verify that the lead guest's travel method (train vs. flight/bus) is correctly mapped to condition b.
- Confirm that the arrival time (d) is interpreted correctly (≥22:00 on check-in date).
- If the first condition (a AND e) is true but the selected hotel is incorrect, re-evaluate the condition mapping.

Current observations and environment feedback always override this skill.