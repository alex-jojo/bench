

### Reusable Skill for Hotel Selection

**Rule:**  
If the lead guest's **first visit** (e) is **true**, and the **hotel arrival is at or after 22:00 on the check-in date** (d), and the **arrival is by train** (b), and the **lead guest is traveling alone** (f is false), then select **Songting Hotel**.  

**Else if** the lead guest is **not on their first visit** (e is false), **hotel arrival is at or after 22:00** (d), and the **arrival is by train** (b), select **Yunbo Hotel**.  

**Else if** the **first meeting starts strictly before 09:00** (a is true), select **Qinglan Hotel**.  

**Default:** Select **Hechuan Hotel** if none of the above conditions apply.  

---

### Supporting Evidence:  
- **H01, H08, H09, H10:** First visit (e), arrival after 22:00 (d), train (b), and alone (f false) → **Songting Hotel**.  
- **H02, H13:** Not first visit (e false), arrival after 22:00 (d), train (b) → **Yunbo Hotel**.  
- **H07, H05:** Meeting starts before 09:00 (a true) → **Qinglan Hotel** (though H05 feedback was false, suggesting possible exceptions).  
- **H16, H12, H17:** Default to **Hechuan Hotel** when conditions are not met.  

**Unresolved Alternatives:**  
- The rule does not fully explain cases like **H20** (e true, d true, b true, f true → Yunbo) or **H07** (a true → Qinglan but other conditions may override).  
- The interaction between **number of travelers (f)** and **arrival method (b)** requires further refinement.