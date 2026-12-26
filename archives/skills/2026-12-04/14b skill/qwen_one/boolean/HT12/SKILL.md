

### Reusable Skill for Hotel Selection

**Rule:**  
If the lead guest's **first visit** to the destination city (e) **and** the **arrival time is after 22:00** on the check-in date (d), then select **Songting Hotel**.  
Otherwise, if the **arrival is by train** (b) **and** the **arrival time is after 22:00** (d), select **Yunbo Hotel**.  
Otherwise, if the **stay is at least 3 consecutive nights** (c) **and** the **lead guest has visited before** (¬e), select **Hechuan Hotel**.  
Default: **Qinglan Hotel**.

**Supporting Trajectory IDs:**  
- **H01:** e (first visit), d (arrival after 22:00) → Songting Hotel.  
- **H11:** ¬e (visited before), b (train), d (arrival after 22:00) → Qinglan Hotel (counterexample for Yunbo rule).  
- **H12:** b (train), d (arrival after 22:00) → Songting Hotel (counterexample for Yunbo rule).  
- **H19:** ¬e (visited before), c (3 nights) → Songting Hotel (counterexample for Hechuan rule).  

**Unresolved Alternatives:**  
- The rule for Yunbo Hotel (b ∧ d) may conflict with Songting Hotel in some cases (e.g., H12).  
- The Hechuan Hotel rule (c ∧ ¬e) may not fully align with all data (e.g., H19).  

**Instance-Specific Guidance:**  
- Prioritize **e ∧ d** for Songting Hotel.  
- Use **b ∧ d** for Yunbo Hotel only when e is false.  
- Apply **c ∧ ¬e** for Hechuan Hotel when d is false.  
- Default to Qinglan Hotel if no conditions match.