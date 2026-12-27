

```markdown
# Hotel Selection Decision Procedure

## Conditions and Hotel Mapping
If the lead guest's final intercity leg is a **train** (condition **b** is true), select **Yunbo Hotel**.  
If the hotel arrival is at or after 22:00 on the check-in date (condition **d** is true), select **Qinglan Hotel**.  
If the booking covers at least three consecutive nights (condition **c** is true), select **Hechuan Hotel**.  
Default: **Songting Hotel** if none of the above conditions apply.

## Condition Evaluation Order
1. **a** (meeting before 09:00 on the day after check-in)  
2. **b** (train arrival)  
3. **c** (three consecutive nights)  
4. Default (d, e, f, or other)

## Key Conflicts and Resolutions
- **Condition b (train)**: Conflicts between **Yunbo Hotel** (H01) and **Hechuan Hotel** (H11) arise, but H01 explicitly confirms **Yunbo Hotel** when **b** is true.  
- **Condition d (arrival after 22:00)**: Maps to **Qinglan Hotel** in H11 and H20.  
- **Condition c (three nights)**: Conflicts between **Songting Hotel** (H06) and **Hechuan Hotel** (H07), but H12 and H13 prioritize **Hechuan Hotel** when **c** is true.  
- **Condition a (meeting before 09:00)**: Conflicts between **Songting Hotel** (H02, H14) and **Hechuan Hotel** (H08, H19), but H02 explicitly confirms **Songting Hotel** when **a** is true.  

## Instance-Specific Guidance
- **Train arrival (b true)**: Use **Yunbo Hotel** as per H01.  
- **Arrival after 22:00 (d true)**: Use **Qinglan Hotel**.  
- **Three-night stay (c true)**: Use **Hechuan Hotel**.  
- **Meeting before 09:00 (a true)**: Use **Songting Hotel**.  
- **Default**: Use **Songting Hotel** if no conditions apply.  

## Unresolved Alternatives
- **Condition a** may map to **Hechuan Hotel** in some cases (H08, H19), but H02 confirms **Songting Hotel**.  
- **Condition b** may map to **Hechuan Hotel** when combined with **d** (H11), but H01 confirms **Yunbo Hotel**.  
- **Condition c** may map to **Songting Hotel** (H06) or **Hechuan Hotel** (H12), but the default is **Songting Hotel**.  

## Final Decision
When the first true condition is **b** (train arrival), select **Yunbo Hotel**.  
When the first true condition is **d** (arrival after 22:00), select **Qinglan Hotel**.  
When the first true condition is **c** (three nights), select **Hechuan Hotel**.  
Otherwise, use **Songting Hotel** as the default.  
```