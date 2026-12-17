

```markdown
**Skill:** When the first meeting starts strictly before 09:00 on the day after check-in (condition `a`), select **Qinglan Hotel**. If the lead guest arrives by train (`b` is true) and the stay is for three consecutive nights (`c` is true), select **Hechuan Hotel**. If the lead guest is visiting the city for the first time (`e` is true) and the arrival is at or after 22:00 (`d` is true), select **Hechuan Hotel**. If none of the above, default to **Songting Hotel** if the stay is for two consecutive nights (`c` is false) and the arrival is at or after 22:00 (`d` is true). Unresolved: Conflicts arise when `a` and `b` are both true (e.g., H02), and when `e` and `d` are true but the correct hotel varies (e.g., H09 vs. H13).
```