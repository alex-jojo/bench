

```markdown
## Skill: Hotel Selection Based on Trip Conditions

**Guidance:**
- **Condition a (Meeting before 09:00):** Select **Songting Hotel**.
- **Condition c (Three consecutive nights):** Select **Yunbo Hotel**.
- **Condition d (Arrival after 22:00 on check-in date):** Select **Hechuan Hotel**.
- **Default:** If none of the above, select **Qinglan Hotel**.

**Unresolved Alternatives:**
- Conflicts arise when multiple conditions overlap (e.g., `c` and `a` both true). Prioritize `a` over `c` based on feedback.
- Edge cases (e.g., `d` and `e` interactions) require further data to refine rules.
```