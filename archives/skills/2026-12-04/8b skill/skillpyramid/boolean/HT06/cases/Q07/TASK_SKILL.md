# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and the trip itinerary, using a structured evaluation of conditions a-f in order.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival after 22:00), e (first visit), and f (multiple travelers) sequentially.
2. **Condition Mapping**: 
   - If **condition a** is true (meeting before 09:00), select **Qinglan Hotel** (via HT-ht06-h20).
   - If **condition b** is true (train arrival), select **Yunbo Hotel** (via HT-ht06-h11).
   - If **condition c** is true (three consecutive nights), select **Hechuan Hotel** (via ht-ht06-h14).
   - If **condition d** is true (arrival after 22:00), select **Qinglan Hotel** (via HT-ht06-h20).
   - If **condition e** is true (first visit), select **Hechuan Hotel** (via condition-evaluation-hechuan).
   - If **condition f** is true (multiple travelers), select the default (Songting Hotel).
3. **Default Policy**: If all conditions are false, select **Songting Hotel**.

## Retrieved Lessons
- **HT-ht06-h20**: Qinglan Hotel is selected if condition `a` (meeting before 09:00) or `d` (arrival after 22:00) is the first true condition.
- **HT-ht06-h11**: Yunbo Hotel is selected if condition `b` (train arrival) is the first true condition.
- **ht-ht06-h14**: Hechuan Hotel is selected if condition `c` (three consecutive nights) is the first true condition.
- **condition-evaluation-hechuan**: Hechuan Hotel is selected if condition `e` (first visit) is true and all prior conditions (a-d) are false.
- **condition-evaluation**: Conditions must be evaluated in strict order (a → b → c → d → e → f), with the first true condition overriding all others.

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
   - **Yes** → Select **Qinglan Hotel** (via HT-ht06-h20).  
   - **No** → Proceed to Condition b.
2. **Check Condition b**: Is the lead guest's final intercity leg a train?  
   - **Yes** → Select **Yunbo Hotel** (via HT-ht06-h11).  
   - **No** → Proceed to Condition c.
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **Yes** → Select **Hechuan Hotel** (via ht-ht06-h14).  
   - **No** → Proceed to Condition d.
4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - **Yes** → Select **Qinglan Hotel** (via HT-ht06-h20).  
   - **No** → Proceed to Condition e.
5. **Check Condition e**: Is this the lead guest's first visit to the city?  
   - **Yes** → Select **Hechuan Hotel** (via condition-evaluation-hechuan).  
   - **No** → Proceed to Condition f.
6. **Check Condition f**: Are there at least two people on the trip?  
   - **Yes** → Select default (Songting Hotel).  
   - **No** → Select default (Songting Hotel).

## Cautions
- **Condition Order**: Conditions must be evaluated in strict order (a → b → c → d → e → f). Do not skip or reorder.
- **First True Condition**: The first true condition determines the hotel; subsequent conditions are ignored.
- **Default Policy**: Only use Songting Hotel if all conditions are false.
- **Ambiguity in Arrival Time**: Ensure precise interpretation of arrival time relative to 22:00 (e.g., 00:20 on the day after check-in is after 22:00).

Current observations and environment feedback always override this skill.