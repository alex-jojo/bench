# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (a-f) to select a contract hotel for a business trip, defaulting to Qinglan Hotel if no conditions are met.

## Possible Strategies
Evaluate conditions in order: 
1. Check if the first meeting starts before 09:00 AND it's the lead guest's first visit AND at least two people are traveling (a AND e AND f)
2. If not, check if the final intercity leg is a train AND arrival is at or after 22:00 (b AND d)
3. If not, check if the stay is at least three consecutive nights (c)
4. If all are false, default to Qinglan Hotel

## Retrieved Lessons
- From hotel-selection-abstract-framework: Conditions must be evaluated in sequence, with the first true condition determining the hotel selection.
- From HT-ht11-abstract-decision-tree: Conditions may involve combinations of facts (e.g., a AND e) and must be evaluated in order.
- From HT-ht11-h09: Arrival time comparisons with 22:00 cutoff are critical for certain conditions.

## Execution Checklist
1. **Check Condition a (Meeting before 09:00):** 
   - Meeting starts at 09:30 → false
2. **Check Condition b (Train travel):** 
   - Final leg is high-speed train → true
3. **Check Condition d (Arrival ≥ 22:00):** 
   - Arrival at 19:30 → false
4. **Evaluate Combined Condition (b AND d):** 
   - (true AND false) → false
5. **Check Condition c (Three nights):** 
   - Stay is one night → false
6. **Default to Qinglan Hotel:** 
   - All conditions false → select Qinglan Hotel

## Cautions
- Must strictly follow the 09:00 meeting time cutoff for condition a.
- Train travel (b) is only valid for intercity trains, not local transfers.
- The three conditions must be evaluated in exact order with no skipping.
- The default option (Qinglan Hotel) is used only when all conditions are explicitly false.

Current observations and environment feedback always override this skill.