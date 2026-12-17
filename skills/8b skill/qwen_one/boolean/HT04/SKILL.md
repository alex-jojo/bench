

```markdown
## Skill: Hotel Selection Based on Trip Conditions

**Guidance:**
- **Priority 1:** If the meeting starts strictly before 09:00 (a = true) and the lead guest is visiting for the first time (e = true), choose **Songting Hotel**.
- **Priority 2:** If the meeting starts strictly before 09:00 (a = true) and there are **multiple travelers** (f = true), choose **Hechuan Hotel**.
- **Priority 3:** If the lead guest arrives by **train** (b = true) and arrives **after 22:00** on the check-in date (d = true), choose **Qinglan Hotel**.
- **Priority 4:** If the stay spans **three consecutive nights** (c = true) and the lead guest is visiting for the first time (e = true), choose **Songting Hotel**.
- **Default:** If none of the above apply, choose **Hechuan Hotel** when multiple travelers are present (f = true), or **Yunbo Hotel** otherwise.

**Unresolved Alternatives:**
- Conflicts arise when multiple conditions overlap (e.g., a = true and b = true). The priority order (e.g., a > b) may need adjustment based on additional data.
- Cases with arrival by train (b = true) but arrival before 22:00 (d = false) require further differentiation.
```