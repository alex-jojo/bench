

Based on the analysis of the provided examples, the correct hotel selection is determined by the first true condition among **a**, **b**, or **c**, with the following pattern:

- **Condition a (meeting before 09:00)**: When the meeting starts at **08:59**, the hotel is **Qinglan**. If the meeting starts at **08:30**, the hotel is **Songting**.
- **Condition b (arrived by train)**: When the lead guest arrives by **train** (not coach, flight, or car), the hotel is **Yunbo** if the stay is for **3 nights** or **Hechuan** if the stay is for **2 nights**.
- **Condition c (3 consecutive nights)**: When the stay is for **3 nights**, the hotel is **Yunbo** if the arrival is **after 22:00**, or **Hechuan** if the arrival is **before 22:00**.
- **Default**: If none of the above conditions apply, the hotel is **Qinglan**.

### Skill (Markdown)
```markdown
If the first true condition among a, b, or c is **a (meeting before 09:00)**:  
- **Qinglan** if the meeting starts at **08:59**.  
- **Songting** if the meeting starts at **08:30**.  

If the first true condition is **b (arrived by train)**:  
- **Yunbo** if the stay is for **3 nights**.  
- **Hechuan** if the stay is for **2 nights**.  

If the first true condition is **c (3 consecutive nights)**:  
- **Yunbo** if the arrival is **after 22:00**.  
- **Hechuan** if the arrival is **before 22:00**.  

Default: **Qinglan** if no conditions apply.
```

### Instance-Specific Guidance
- **Condition a** is prioritized over **b** and **c**.  
- **Condition b** (train arrival) is only valid if the lead guest has **not visited the city before** (e.g., first-time visitors).  
- **Condition c** (3 nights) overrides other conditions if the stay is for exactly 3 nights.  
- **Default** applies when the first true condition is **d (arrival after 22:00)**, **e (first visit)**, or **f (at least 2 travelers)**.  

Unresolved alternatives: When **a** and **b** both apply, the hotel is determined by the **arrival time** (before/after 22:00).