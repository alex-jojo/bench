<trajectory_skill id="H04">


**Skill Extracted:**  
If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition **a** is true), the required hotel is **Hechuan Hotel**.  

**Evidence:**  
- Example input: Meeting at 08:30 (before 09:00) → **Hechuan Hotel** was selected, confirmed as correct.  
- Conditions: **a** is true, **f** (at least two people) is false, **e** (first visit) is true, but **a** takes precedence.  

**Unresolved Alternatives:**  
- If **a** is false, other conditions (e.g., **b**, **c**, **d**) may apply, but their mappings to hotels are not determined in this example.  
- The example does not clarify how **b** (train travel) or **d** (arrival after 22:00) would influence the hotel choice.  

**Instance-Specific Guidance:**  
- Prioritize **condition a** if the meeting time meets the criteria.  
- If **a** is false, evaluate **b**, **c**, or **d** in order, but their hotel mappings remain unknown based on this example.  

**Label Mapping (from example):**  
- **a** → **Hechuan Hotel** (confirmed).  
- Other conditions (b, c, d, e, f) are not explicitly mapped here.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
When the lead guest's final intercity leg is a train (high-speed or conventional), the hotel is **Hechuan Hotel**. This applies when the arrival is after 22:00 on check-in day (d = true) and the stay is for three nights (c = true), but **condition b takes precedence** over other rules.  

**Instance-Specific Guidance:**  
- **Condition b** (train travel) is true, overriding other conditions.  
- **Hechuan Hotel** is selected due to the train arrival and three-night stay, even though arrival is after 22:00.  
- **Unresolved Alternative:** If the intercity leg were a flight or bus, the hotel might differ, but the train-specific rule applies here.  

**Supporting Trajectory:** H06 (correct label confirmed).
</trajectory_skill>

<trajectory_skill id="H14">


**Skill:**  
When a meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true), the required hotel is **Hechuan Hotel**. This applies when the lead guest is visiting for the first time (e is true), the booking covers three nights (c is true), and the trip includes at least two travelers (f is true).  

**Unresolved Alternatives:**  
- If condition **b** (intercity leg type) is true (e.g., train), the hotel might differ, but this case uses a coach, so **b** is false.  
- If arrival time is at or after 22:00 (condition **d** is true), the hotel selection could vary, but this case arrives at 21:59, so **d** is false.  

**Instance-Specific Guidance:**  
In this scenario, **a** is true, and the lead guest’s first visit (e) and group size (f) align with the criteria for **Hechuan Hotel**. No other conditions override this decision.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
If the lead guest's first meeting after check-in starts strictly before 09:00 (a is true), the contract hotel is **Songting Hotel**. This overrides other conditions. If a is false, evaluate the next condition (b: train → Yunbo Hotel), then (c: three nights → Hechuan Hotel), and finally the default (arrival at 22:00 or later → Qinglan Hotel).  

**Observations:**  
- **a is true** (meeting at 08:30).  
- **b is true** (high-speed train).  
- **c is true** (3 nights).  
- **d is true** (arrival at 23:00).  
- **e is true** (first visit).  
- **f is true** (2 travelers).  

**Resolution:**  
The first true condition is **a**, so **Songting Hotel** is selected. The submitted label "Qinglan Hotel" (default) was incorrect.  

**Unresolved Alternative:**  
If the meeting time were at 09:00 or later, **b** (train) would take precedence, but in this case, **a** is valid.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the given instance, the lead guest arrives by train (condition **b = true**), which is the first true condition evaluated. The other conditions (a = false, c = true, d = false, e = true, f = false) do not override this. Since the correct hotel is **Hechuan Hotel**, the rule is triggered by condition **b** (train arrival).  

**Unresolved Alternatives:**  
- If the lead guest arrives by train but the hotel is not Hechuan, this would contradict the rule.  
- If condition **c** (three consecutive nights) is true but not evaluated first, it would not override condition **b**.  

**Instance-Specific Guidance:**  
- **Condition b** (train arrival) directly maps to **Hechuan Hotel** in this case.  
- **Condition a** (meeting before 09:00) is false, so it does not apply.  
- **Condition d** (arrival after 22:00) is false, but this is not the determining factor here.  

**Supporting Trajectory ID:** H20.
</trajectory_skill>