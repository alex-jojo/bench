

```markdown
**Skill for Hotel Selection:**

**Conditions and Hotel Mapping:**
1. **If the first meeting starts strictly before 09:00 (a is true) AND the trip includes at least two people (f is true) OR it's the lead guest's first visit (e is true):** Select **Songting Hotel**.
2. **If the hotel arrival is at or after 22:00 on the check-in date (d is true) AND the lead guest's final intercity leg is a train (b is true):** Select **Hechuan Hotel**.
3. **If the booking covers at least three consecutive nights (c is true) AND it's the lead guest's first visit (e is true):** Select **Qinglan Hotel**.
4. **Default (if all three conditions are false):** Select **Yunbo Hotel**.

**Instance-Specific Guidance:**
- **Prioritize Condition 1** for early meetings with multi-person trips or first-time visitors.
- **Condition 2** applies when late-night arrivals (≥22:00) coincide with train travel.
- **Condition 3** targets long stays (≥3 nights) for first-time visitors.
- **Unresolved Alternative:** Cases where multiple conditions overlap (e.g., a true + d true + c true) may require further clarification, but the first applicable condition takes precedence.
```