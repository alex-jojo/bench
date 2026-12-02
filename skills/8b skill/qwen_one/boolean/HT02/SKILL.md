

```markdown
**Skill for Selecting Contract Hotel:**

**Priority Rules:**
1. **If the first meeting starts strictly before 09:00 (a = true)** → **Qinglan Hotel**.
2. **If the lead guest arrives by train (b = true)** → **Hechuan Hotel**.
3. **If the booking covers at least three consecutive nights (c = true)** → **Hechuan Hotel**.
4. **Default**: **Songting Hotel** (if none of the above conditions are met).

**Instance-Specific Guidance:**
- **Qinglan Hotel** is preferred when the meeting time is early (before 09:00) and other conditions (train arrival, three nights) are not met.
- **Hechuan Hotel** is selected for train arrivals or three-night stays, even if the meeting time is after 09:00.
- **Songting Hotel** is the default when no priority conditions apply (e.g., single-night stays, first visit with flight arrival).

**Unresolved Alternatives:**
- Conflicts arise when multiple conditions (e.g., a = true and b = true) overlap, but feedback indicates that the priority rule (a > b > c) resolves these cases.
- The role of `e` (first visit) and `d` (arrival time ≥ 22:00) remains unclear, as they do not consistently map to specific hotels in the data.
```