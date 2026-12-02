

```markdown
### Skill: Hotel Selection Based on Travel Conditions

**Rule 1 (Priority):**  
If the **first meeting starts strictly before 09:00** on the morning after check-in (condition **a**), select **Songting Hotel**.  
- Example: H02 (meeting at 08:30), H11 (meeting at 08:30), H15 (meeting at 08:30).

**Rule 2 (Next Priority):**  
If the **arrival is at or after 22:00** on the check-in date **and** it is the lead guest's **first visit** (conditions **d** and **e**), select **Qinglan Hotel**.  
- Example: H01 (arrival at 22:30, first visit).

**Rule 3 (Next Priority):**  
If it is the lead guest's **first visit** **and** there are **at least two people** on the trip (conditions **e** and **f**), select **Yunbo Hotel**.  
- Example: H07 (first visit, 2 travelers), H17 (first visit, 2 travelers), H19 (first visit, 2 travelers).

**Default:**  
If none of the above apply, select **Hechuan Hotel**.  
- Example: H18 (no conditions met), H20 (arrival after 22:00 but only the lead guest, so Rule 2 not triggered).

---

### Unresolved Alternatives:  
- **H03** and **H12** contradict the rules. In H03, Rule 1 (a is true) should trigger Songting, but the submission was incorrect. In H12, Rule 2 (d and e) should trigger Qinglan, but the answer was Yunbo. These may involve unaccounted conditions (e.g., intercity travel type or number of nights).  
- **H14** and **H16** show that **intercity travel type** (train vs. car) or **arrival time near 22:00** might influence outcomes, but these are not explicitly captured in the current rules.
```