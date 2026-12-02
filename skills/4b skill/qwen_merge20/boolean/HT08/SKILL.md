

```markdown
# Hotel Selection Decision Procedure

## Conditions Evaluation Order
1. **a** (Meeting before 09:00 on check-in day)
2. **b** (Train arrival, not bus/flight/car)
3. **c** (3+ consecutive nights)
4. **d** (Arrival at or after 22:00)
5. **e** (First visit)
6. **f** (At least 2 travelers)

## Hotel Mapping Rules
- **a is true**: Songting Hotel  
- **b is true**: Yunbo Hotel  
- **c is true**: Songting Hotel  
- **d is true**: Qinglan Hotel  
- **e is true**: Hechuan Hotel  
- **f is true**: Hechuan Hotel  

## Conflict Resolution
- **b** (train arrival) is prioritized over **a** (meeting time) and **c** (3-night stay) when both are true.  
- **d** (arrival after 22:00) overrides **a** and **c** if applicable.  
- **e** (first visit) and **f** (group size) are secondary to earlier conditions.  

## Instance-Specific Guidance
- **Train arrival (b true)** → **Yunbo Hotel** (confirmed in H01, H03, H16).  
- **Meeting before 09:00 (a true)** → **Songting Hotel** (H02, H04, H14, H15).  
- **3-night stay (c true)** → **Songting Hotel** (H06).  
- **Arrival after 22:00 (d true)** → **Qinglan Hotel** (H16).  
- **First visit (e true)** → **Hechuan Hotel** (H10, H19).  
- **Group travel (f true)** → **Hechuan Hotel** (H18).  

## Default
If none of the above conditions apply, default to **Qinglan Hotel** (unless overridden by **d** or **e**/**f**).  

## Final Answer
**Yunbo Hotel** (when train arrival is the first true condition).  
```