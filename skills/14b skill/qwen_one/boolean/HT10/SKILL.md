

### Reusable Skill for Hotel Selection

**Rule:**  
Evaluate the following conditions in order:  
1. **If** the lead guest arrives by **train** (b = true) **and** there are **at least two people** on the trip (f = true), **choose Yunbo Hotel**.  
2. **If** the stay is for **three or more consecutive nights** (c = true) **and** the lead guest is visiting the city for the **first time** (e = true), **choose Qinglan Hotel**.  
3. **If** the first meeting starts **strictly before 09:00** (a = true) **and** the hotel arrival is **at or after 22:00** on the check-in date (d = true), **choose Hechuan Hotel**.  
4. **Default** to **Songting Hotel** if none of the above conditions are met.

---

### Supporting Examples and Guidance  

- **Yunbo Hotel** is selected when **b AND f** are true (e.g., H09, H12).  
- **Qinglan Hotel** is selected when **c AND e** are true (e.g., H07, H08).  
- **Hechuan Hotel** is selected when **a AND d** are true (e.g., H01, H10).  
- **Songting Hotel** is the default (e.g., H02, H20).  

---

### Unresolved Alternatives  
- Some cases (e.g., H03, H14) suggest the conditions may interact with **d** (arrival time) or **a** (meeting time) in more nuanced ways, but the above rule covers most consistent patterns.  
- Further refinement may be needed for edge cases involving **d**, **f**, or **b** when combined with other factors.