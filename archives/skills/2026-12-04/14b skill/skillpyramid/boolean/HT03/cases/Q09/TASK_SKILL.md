# Hotel Selection Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on a structured evaluation of six conditions (a-f) in a strict order, with a default fallback when no conditions apply.

## Possible Strategies
Evaluate conditions in the strict order a → b → c → d → e → f. Apply the first true condition to select the corresponding hotel. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Provides the procedural schema for evaluating conditions in order, emphasizing strict sequence and first-matched rule application.
- **hotel-selection-ordered-condition-evaluation**: Defines the abstract pattern for sequential condition evaluation, confirming the order a → b → c → d → e → f.
- **hotel-selection-condition-order**: Reinforces the importance of evaluating conditions in the correct sequence, with default fallback only when all conditions are false.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date and arrival time
   - Meeting schedule (start time after check-in)
   - Travel mode for the lead guest’s final intercity leg
   - Visit status (first-time visitor or not)
   - Number of travelers (group size)
   - Duration of stay (consecutive nights)

2. **Evaluate conditions in sequence**:
   - **Condition a**: Is the first meeting after check-in strictly before 09:00? (False in this case, as meeting starts at 09:00)
   - **Condition b**: Is the lead guest’s final intercity leg a train (high-speed or conventional)? (True: conventional passenger train)
   - **Condition c**: Is the booking for at least three consecutive nights? (True, but condition b is evaluated first)
   - **Condition d**: Is arrival at or after 22:00 on the check-in date? (True, but condition b is evaluated first)
   - **Condition e**: Is this the lead guest’s first visit to the city? (True, but condition b is evaluated first)
   - **Condition f**: Are at least two people on the trip? (True, but condition b is evaluated first)

3. **Select the hotel**:
   - The first true condition is **b** (train travel). Based on historical examples (e.g., HT-ht03-h06, HT-ht03-h05), **Yunbo Hotel** is the correct mapping for condition b.

4. **Default fallback**:
   - Only used if all conditions are false. Not applicable here.

## Cautions
- **Strict condition order**: Conditions must be evaluated in the sequence a → b → c → d → e → f. Skipping or reordering may lead to incorrect selections.
- **Hotel mapping ambiguity**: The exact hotel-to-condition mappings are not explicitly provided in the task. Historical examples (e.g., HT-ht03-h06, HT-ht03-h05) suggest that **Yunbo Hotel** maps to condition b (train travel), but this should be validated against the company’s policy.
- **Default hotel uncertainty**: The default hotel is not explicitly defined in the task. It should only be used when all conditions are false.

Current observations and environment feedback always override this skill.