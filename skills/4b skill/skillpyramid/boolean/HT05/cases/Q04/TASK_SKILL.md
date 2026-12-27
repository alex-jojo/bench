# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel details, meeting schedule, and company policy.

## Possible Strategies
Evaluate the six conditions in order: a (meeting timing), b (transport type), c (stay duration), and default. The first true condition determines the hotel. If all are false, use the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, the hotel is determined by the lead guest's first visit (e) and transport type (b). When a is true, the correct hotel is **Songting Hotel** (as per HT-ht05-h03).
- **Condition b (train arrival)**: If true, the hotel is determined by the stay duration (c) and arrival timing (d). For three nights and arrival after 22:00, the hotel is **Qinglan Hotel** (HT-ht05-h13).
- **Condition c (3+ nights)**: If true, the hotel is determined by the lead guest's first visit (e) and arrival timing (d). When e is false (visited before) and d is false (arrival before 22:00), the hotel is **Hechuan Hotel** (HT-ht05-h01).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - True (08:59) → Use **Songting Hotel** (confirmed by HT-ht05-h03).  
2. **Check condition b**: Final intercity leg is a train.  
   - False (coach) → Skip.  
3. **Check condition c**: Booking covers at least three nights.  
   - True (3 nights) → If a is false, use this.  
4. **Check condition d**: Arrival at or after 22:00.  
   - False (21:59) → Skip.  
5. **Check condition e**: First visit to the city.  
   - False (visited before) → Skip.  
6. **Check condition f**: At least two travelers.  
   - True (2 travelers) → If all previous conditions fail, use this.  

## Cautions
- Feedback overrides submissions. If "Qinglan Hotel" was ruled out, **Songting Hotel** is correct under condition a.  
- Always prioritize condition a when true, as it overrides other conditions.  
- If condition a is unverified, check condition e or f for alternative mappings.  
- Avoid assuming transport type or visit status unless explicitly stated.