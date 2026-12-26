

**Skill for Hotel Selection:**

**Priority Rules:**
1. **Train Arrival (b = true)**: If the lead guest arrives by intercity train (excluding flights, buses, or cars), select **Yunbo Hotel**.
2. **Early Meeting (a = true) + Late Arrival (d = true)**: If the first meeting is before 09:00 and arrival is after 22:00 on check-in date, select **Hechuan Hotel**.
3. **Two Travelers (f = true) + Early Meeting (a = true)**: If there are two people and the first meeting is before 09:00, select **Qinglan Hotel**.
4. **Three Consecutive Nights (c = true)**: If the stay spans three or more nights, select **Qinglan Hotel**.
5. **Late Arrival (d = true)**: If arrival is after 22:00 on check-in date, select **Songting Hotel**.
6. **Default**: If none of the above apply, select **Hechuan Hotel**.

**Unresolved Alternatives:**
- Cases where **a = true** and **d = true** (e.g., H01, H02) yield conflicting results (Hechuan vs. Songting). Further data is needed to resolve this ambiguity.
- **Train arrival (b = true)** with **a = true** (e.g., H18) selects Yunbo, but H03 (b = true, a = false) fails, suggesting additional conditions may apply.