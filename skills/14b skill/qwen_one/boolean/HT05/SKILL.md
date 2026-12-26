

### Skill: Hotel Selection Based on Travel Conditions

**Rule:**  
If the booking covers at least three consecutive nights (c is true) **and** the hotel arrival is at or after 22:00 on the scheduled check-in date (d is true), select **Qinglan Hotel**.  
If the lead guest arrives by train (b is true), the stay is for three consecutive nights (c is true), **and** it's their first visit (e is true), select **Songting Hotel**.  
If the first meeting starts before 09:00 (a is true) **and** there are at least two travelers (f is true), select **Hechuan Hotel**.  
Otherwise, select **Yunbo Hotel**.

---

### Instance-Specific Guidance:
- **Qinglan Hotel** is prioritized when the stay is for **3+ nights** and the arrival is **after 22:00** (e.g., H02, H04, H13, H20).  
- **Songting Hotel** is selected for **first-time visitors** arriving by **train** with a **3-night stay** (e.g., H04).  
- **Hechuan Hotel** applies when there are **2+ travelers** and the **first meeting starts before 09:00** (e.g., H11).  
- **Yunbo Hotel** is the fallback when none of the above conditions are met (e.g., H12, H16, H17).

---

### Unresolved Alternatives:
- Cases where multiple conditions overlap (e.g., H05: b, c, e, d true but answer was Hechuan) may require additional constraints not captured here.  
- The role of **e (first visit)** in overriding other conditions (e.g., H04 vs. H13) needs further validation.  
- The impact of **arrival method (b)** and **meeting time (a)** when combined with other factors remains ambiguous in some cases.