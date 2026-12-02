

### Skill for Hotel Selection Based on Travel Conditions

#### **Rule:**
1. **If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (a = true)**, select **Songting Hotel**.
2. **If the lead guest arrives at or after 22:00 on the check-in date (d = true) AND the trip includes at least two people (f = true)**, select **Hechuan Hotel**.
3. **If the stay includes at least three consecutive nights (c = true) AND the lead guest is visiting the city for the first time (e = true)**, select **Yunbo Hotel**.
4. **Default to Qinglan Hotel** if none of the above conditions are met.

---

#### **Supporting Trajectories:**
- **H01, H02, H06, H08, H13, H14, H15, H17, H19** align with the above conditions.
- **H07** matches condition 3 (c = true, e = true → Yunbo Hotel).
- **H14, H17, H19** match condition 2 (d = true, f = true → Hechuan Hotel).
- **H08, H13** match condition 1 (a = true → Songting Hotel).

---

#### **Unresolved Alternatives:**
- **H06** (correct answer: Songting Hotel) does not trigger any of the above conditions (a = false, d = false, c = false, e = true, f = true). This case may involve an unaccounted rule or exception.
- **H20** (correct answer ≠ Qinglan) lacks sufficient data to determine the correct condition.

---

#### **Instance-Specific Guidance:**
- Prioritize **a** (early meeting) first, then **d & f** (late arrival + group travel), then **c & e** (long stay + first visit). Default to **Qinglan Hotel** if no conditions apply.