

```markdown
## Skill for Hotel Selection

**Guidance:**
- **Qinglan Hotel** is selected when the lead guest is visiting for the first time (e = true), the first meeting starts strictly before 09:00 (a = true), and the hotel arrival is at or after 22:00 on the check-in date (d = true).
- **Hechuan Hotel** is chosen when the lead guest is visiting for the first time (e = true), the first meeting starts before 09:00 (a = true), but the arrival is before 22:00 (d = false), or when the lead guest has visited before (e = false) and the trip involves a train arrival (b = true) with a stay of three consecutive nights (c = true).
- **Songting Hotel** is selected when the trip involves a train arrival (b = true) and the stay is three consecutive nights (c = true).
- **Yunbo Hotel** is the default when none of the above conditions apply, typically when the arrival is at or after 22:00 (d = true) but the lead guest has visited the city before (e = false) or when the trip involves a train arrival (b = true) with a non-consecutive stay (c = false).

**Unresolved Alternatives:**
- The exact prioritization of conditions (a, b, c, d, e, f) remains ambiguous, as some cases (e.g., H05) contradict direct mappings. Further data may clarify if train arrival (b) interacts differently with other factors like meeting time (a) or stay duration (c).
```