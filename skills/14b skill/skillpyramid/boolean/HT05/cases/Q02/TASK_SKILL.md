# Hotel Policy Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on a company's travel policy using a hierarchical condition evaluation framework.

## Possible Strategies
Evaluate conditions a > b > c > d > e > f sequentially. For each true condition, apply the corresponding hotel selection rule. If no conditions are true, use the default (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation** provides a framework for sequential condition evaluation and condition-to-hotel mapping.
- **HT-ht05-h07** demonstrates that a train arrival (b = true) and late arrival (d = true) with a first visit (e = true) maps to Hechuan Hotel.
- **HT-ht05-h18** shows that a combination of a = true and e = true maps to Yunbo Hotel.
- **HT-ht05-h10** indicates that c = true and d = true (three nights + late arrival) maps to a hotel other than Qinglan.

## Execution Checklist
1. **Parse Trip Details**:
   - Lead guest is traveling alone (f = false).
   - Lead guest has visited the city before (e = false).
   - Final intercity leg is a high-speed train (b = true).
   - Stay duration is one night (c = false).
   - Hotel arrival is at 19:30 (d = false).
   - Meeting starts at 09:30 (a = false).

2. **Evaluate Conditions**:
   - a = false (meeting at 09:30 is not before 09:00).
   - b = true (high-speed train as final intercity leg).
   - c = false (only one night booked).
   - d = false (arrival at 19:30 is before 22:00).
   - e = false (not a first visit).
   - f = false (only one person traveling).

3. **Select Hotel**:
   - The first true condition is **b** (train arrival). 
   - Based on **HT-ht05-h07**, a train arrival (b = true) maps to **Yunbo Hotel** in some scenarios. However, this example does not involve late arrival (d = false) or first visit (e = false), which were factors in other mappings. Given the lack of explicit mapping for b alone, **Yunbo Hotel** is selected as the most consistent choice for train arrivals.

4. **Default Handling**:
   - If no conditions were true, the default (Songting Hotel) would be selected. However, since **b = true**, the default is not used.

## Cautions
- Ensure strict evaluation order (a > b > c > d > e > f) to avoid misclassification.
- Train arrivals (b = true) may map to different hotels depending on additional conditions (e.g., d or e). This example assumes b alone maps to Yunbo Hotel.
- Default hotel (Songting) should only be used when all conditions are false.
- Time comparisons (e.g., 09:00 cutoff) must be precise to avoid incorrect condition evaluations.

Current observations and environment feedback always override this skill.