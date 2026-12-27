

### Skill Induction

**Rule:**  
The hotel is selected based on the first true condition among the following, in order:  
1. **If the final intercity leg is a train (b is true)** → **Songting Hotel**  
2. **If the arrival is at or after 22:00 (d is true)** → **Hechuan Hotel**  
3. **If the stay is for 3 consecutive nights (c is true)** → **Yunbo Hotel**  
4. **Default** → **Qinglan Hotel**  

**Key Observations:**  
- **Train travel (b)** consistently leads to **Songting Hotel** in correct cases (e.g., H06, H13, H17).  
- **Arrival after 22:00 (d)** often maps to **Hechuan Hotel** (e.g., H14, H19) or **Songting Hotel** (e.g., H05, H08).  
- **3-night stays (c)** are linked to **Yunbo Hotel** (e.g., H07, H15).  
- **Default (none of the above)** defaults to **Qinglan Hotel** (e.g., H01, H12).  

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions (e.g., d and c) are true, but the priority of conditions (b > d > c) resolves them.  
- Cases like H17 (b true, but correct answer is Hechuan) suggest exceptions or overlapping rules, but the rule above aligns with most correct cases.  

**Instance-Specific Guidance:**  
- Prioritize **b (train)** over **d (arrival time)** and **c (stay)**.  
- Use **d** for arrival times after 22:00, but **Songting** is chosen in some cases, indicating possible exceptions.  
- **Yunbo** is selected for 3-night stays, but **Songting** is also used in some 3-night cases, suggesting further refinement is needed.  

**Final Rule (Markdown):**  
```markdown
If the final intercity leg is a train, choose **Songting Hotel**.  
Else if the arrival is at or after 22:00, choose **Hechuan Hotel**.  
Else if the stay is for 3 consecutive nights, choose **Yunbo Hotel**.  
Else, choose **Qinglan Hotel**.
```