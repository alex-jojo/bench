---
name: HT-ht06-h01
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The first true condition (a) determines the hotel as **Songting Hotel** when a meeting starts strictly before 09:00 on the morning after check-in. This overrides other conditions. In the example, a is true, and the correct hotel is not Qinglan, indicating Songting is the correct choice.  

**Tested Possibility:**  
- **a = true → Songting Hotel** (confirmed by the example's feedback).  
**Unresolved Alternative:**  
- If a is false, the hotel may depend on other conditions (e.g., d or e), but the example does not test this.  

**Instance-Specific Guidance:**  
- If a is true, select **Songting Hotel**.  
- If a is false, evaluate d (arrival after 22:00) or e (first visit) next.  
- If all conditions fail, default to **Qinglan Hotel** (though this is not tested in the example).  

**Markdown Skill:**  
If the meeting starts before 09:00 on the day after check-in (**a = true**), contract the **Songting Hotel**. Otherwise, evaluate subsequent conditions.
