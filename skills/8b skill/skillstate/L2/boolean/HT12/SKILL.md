

**Skill:**  
If the first meeting starts strictly before 09:00 on the day after check-in (**a** is true) and this is the lead guest's first visit to the city (**e** is true), select **Hechuan Hotel**. If the lead guest arrives via train (**b** is true) and the arrival time is at or after 22:00 on the check-in date (**d** is true), select **Yunbo Hotel**. If the booking covers at least three consecutive nights (**c** is true) and there are at least two people on the trip (**f** is true), select **Songting Hotel**. Otherwise, default to **Qinglan Hotel**.  

**Rationale:**  
- **a AND e** → Hechuan Hotel: Confirmed by HT12-005 (correct) and HT12-007 (correct).  
- **b AND d** → Yunbo Hotel: Aligns with HT12-002 (train arrival and late-night arrival).  
- **c AND f** → Songting Hotel: Matches HT12-006 (three nights and group travel).  
- Default (Qinglan Hotel): Covers remaining cases where no conditions apply.  

**Uncertainty:**  
- The interplay between **a** and **e** may require further refinement if **a** is true but **e** is false (e.g., returning guests).  
- **d** and **f** are explicitly tied to **Yunbo** and **Songting**, but their standalone influence remains untested in the data.  

This policy ensures all six facts (a, b, c, d, e, f) are used exactly once across conditions, aligning with observed patterns while resolving conflicts via training triples.