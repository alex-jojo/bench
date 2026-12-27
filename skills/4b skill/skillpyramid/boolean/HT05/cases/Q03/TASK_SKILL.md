# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on business trip conditions, prioritizing the first true condition (a, b, c) or the default.

## Possible Strategies
Evaluate conditions in order: a (meeting timing), b (transport type), c (stay duration). If none are true, use the default. Conditions involve meeting timing, intercity transport, and stay duration.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, the hotel is **Songting Hotel** (as per HT-ht05-h03).
- **Condition b (train arrival)**: When true with 3-night stay (c), the hotel is **Qinglan Hotel** (HT-ht05-h13).
- **Condition d (arrival after 22:00)**: When true, the hotel is **Qinglan Hotel** (HT-ht05-h13).
- **Condition e (first visit)**: When false, the hotel is not determined by this condition (HT-ht05-h09).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **True** (08:59 meeting).  
   - **Select Songting Hotel** (priority condition).  
2. **Check condition b**: Lead guest arrived by train.  
   - **True** (conventional train).  
   - **Override if a is true** (a takes precedence).  
3. **Check condition c**: Booking covers 3 consecutive nights.  
   - **True** (3 nights).  
   - **Override if a is true** (a takes precedence).  
4. **Check condition d**: Arrival after 22:00.  
   - **False** (arrival at 21:59).  
   - **Not applicable**.  
5. **Check condition e**: First visit.  
   - **False** (lead guest has visited before).  
   - **Not applicable**.  
6. **Check condition f**: At least two travelers.  
   - **True** (2 travelers).  
   - **Not applicable** (a is true).  

## Cautions
- **Condition a takes precedence** over b and c.  
- **Feedback overrides** any assumptions; if "Qinglan Hotel" is ruled out, prioritize Songting.  
- **Always verify** the lead guest's first visit status (e) and transportation type (b) when conditions are ambiguous.  
- **Use the default** only if all three conditions (a, b, c) are false.  
Current observations and environment feedback always override this skill.