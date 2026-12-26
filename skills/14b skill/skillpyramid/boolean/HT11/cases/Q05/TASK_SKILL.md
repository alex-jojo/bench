# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options by evaluating six trip attributes (a-f) in a predefined order, selecting the first true condition and mapping it to a specific hotel using lower-level skills.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Check each condition using the trip itinerary data. Select the first true condition and map it to the appropriate hotel via lower-level skills. If all conditions are false, apply the default hotel selection rule.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Evaluates conditions using trip attributes
- HT-ht11-h17: Handles first visit and transport mode evaluation
- HT-ht11-h11: Processes arrival time and meeting schedule checks

## Execution Checklist
1. Parse trip facts against policy conditions:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (False)
   - b: Lead guest's final intercity leg is a train (True)
   - c: Booking covers at least three consecutive nights (False)
   - d: Arrival at or after 22:00 on check-in date (False)
   - e: Lead guest's first visit to destination city (True)
   - f: At least two people on the trip (True)
2. Evaluate conditions in order:
   - Condition 1: a (False)
   - Condition 2: b (True)
   - Condition 3: e (True)
3. Select hotel based on first true condition (b) mapping to Yunbo Hotel

## Cautions
- Requires precise interpretation of time thresholds and condition ordering
- May need clarification on condition-to-hotel mapping if conflicting evidence arises
- Ensure the first true condition is correctly identified and mapped to the appropriate hotel

Current observations and environment feedback always override this skill.