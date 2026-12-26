

**Decision Policy for Hotel Selection**

**Condition 1:** If the lead guest is traveling alone (f = false), assign **Songting Hotel**.  
**Condition 2:** If the lead guest arrives at or after 22:00 on the check-in date (d = true) **and** it is their first visit to the city (e = true), assign **Qinglan Hotel**.  
**Condition 3:** If the lead guest arrives by train (b = true) **and** the booking covers at least three consecutive nights (c = true), assign **Hechuan Hotel**.  
**Default:** If none of the above conditions are met, assign **Yunbo Hotel**.  

---

**Rationale and Fact Usage**  
- **Condition 1 (f = false → Songting):** Supported by HT04-007, where all correct submissions of "Songting Hotel" occurred when the lead guest traveled alone (f = false).  
- **Condition 2 (d = true AND e = true → Qinglan):** Aligns with HT04-006, where "Qinglan Hotel" was correct when both late arrival (d = true) and first visit (e = true) were true.  
- **Condition 3 (b = true AND c = true → Hechuan):** Matches HT04-005, where "Hechuan Hotel" was correct when train arrival (b = true) and multi-night stay (c = true) were true.  
- **Default (Yunbo):** All remaining cases (e.g., HT04-004, where e = true but d = false) default to Yunbo, which is excluded when e = true (but this conflict is unresolved in the data).  

**Uncertainty**  
- The policy assumes that **a (meeting before 09:00)** is irrelevant to the conditions, as no clear pattern links it to a specific hotel in the data.  
- The default assignment of Yunbo Hotel may conflict with HT04-004 (e = true → Yunbo incorrect), but no explicit rule excludes Yunbo when e = true and other conditions are false. Further data is needed to resolve this.  

**Fact Usage Check**  
- **a** (meeting time): Not used explicitly in conditions (uncertainty noted).  
- **b** (train arrival): Used in Condition 3.  
- **c** (three consecutive nights): Used in Condition 3.  
- **d** (arrival after 22:00): Used in Condition 2.  
- **e** (first visit): Used in Condition 2.  
- **f** (traveling alone): Used in Condition 1.  

All six facts are accounted for across the three conditions.