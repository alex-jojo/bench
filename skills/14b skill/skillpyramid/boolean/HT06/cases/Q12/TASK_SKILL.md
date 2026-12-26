# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce company travel policy by selecting the correct contract hotel through sequential evaluation of trip metadata conditions.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) using the lead guest's itinerary, prioritizing early conditions. Use the first true condition to select a hotel, defaulting to the fourth option if all conditions fail.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Provides the abstract pattern for evaluating conditions in sequence
- **HT-ht06-h03**: Demonstrates handling of time-based conditions (e.g., 08:30 meeting) and first-visit logic
- **HT-ht06-h08**: Shows arrival time evaluation against 22:00 cutoff and highlights that a=true does not always map to Songting Hotel
- **HT-ht06-h02**: Confirms that a=true, b=true, c=true maps to Qinglan Hotel
- **HT-ht06-h11**: Establishes that d=true and b=true maps to Yunbo Hotel

## Execution Checklist
1. **Parse trip facts**:
   - a = Meeting starts before 09:00 on morning after check-in (true: 08:30)
   - b = Final intercity leg is a train (true: high-speed train)
   - c = Booking covers ≥3 consecutive nights (true: 3 nights)
   - d = Arrival ≥22:00 on check-in date (false: 19:30)
   - e = First visit to destination city (true)
   - f = ≥2 travelers including lead guest (false: only lead guest)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: a AND e → true (08:30 meeting + first visit)
   - **Condition 2**: b AND f → false (train + ≥2 travelers)
   - **Condition 3**: c AND d → false (3 nights + arrival ≥22:00)

3. **Map first true condition to hotel**:
   - Condition 1 (a AND e) maps to **Songting Hotel** per HT-ht06-h03
   - Conditions 2 and 3 are false, so no override

4. **Apply default if all conditions false**:
   - Not needed here as Condition 1 is true

## Cautions
- Must strictly follow condition evaluation order (a → e → b → f → c → d)
- Arrival time comparisons require local time zone awareness (19:30 < 22:00)
- Default hotel selection must be explicitly defined (fourth option if all conditions false)
- Ensure each of the six facts (a-f) is used exactly once across conditions
- HT-ht06-h08 shows that a=true does not always map to Songting Hotel, but in this case, a AND e being true confirms it

Current observations and environment feedback always override this skill.