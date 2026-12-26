

```markdown
**Skill for Hotel Selection:**

1. **Qinglan Hotel** is selected if the meeting starts strictly before 09:00 (condition `a`) **and** the booking covers at least three consecutive nights (condition `c`).  
   - *Supporting Trajectories:* H01, H05, H16, H19.  

2. **Hechuan Hotel** is selected if the lead guest is visiting the city for the first time (condition `e`) **and** the hotel arrival is before 22:00 on the check-in date (condition `d` is false).  
   - *Supporting Trajectories:* H09, H15.  

3. **Yunbo Hotel** is selected if the lead guest arrives by train (condition `b` is true) **and** there are at least two travelers (condition `f`).  
   - *Supporting Trajectories:* H02 (implied by feedback), H10 (implied by feedback).  

4. **Default (Songting Hotel)** is selected if none of the above conditions apply.  
   - *Supporting Trajectories:* H13, H20.  

**Unresolved Alternatives:**  
- Condition 3 (Yunbo Hotel) may conflict with other rules in edge cases (e.g., H10). Further data is needed to confirm if `b` and `f` override other conditions.  
- The interaction between `d` and `e` in H13 (where `d` is true but Hechuan was selected) suggests additional nuance in the logic.  
```