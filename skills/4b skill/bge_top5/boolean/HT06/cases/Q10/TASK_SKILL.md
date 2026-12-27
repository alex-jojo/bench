<trajectory_skill id="H03">


**Skill:**  
If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition **a** is true), the contract hotel is **Songting Hotel**.  

**Evidence:**  
- The example input satisfies **a** (meeting at 08:30) and the correct label is **Songting Hotel**.  
- **a** is the first true condition in the hierarchy, overriding other conditions (e.g., **b** or **e**).  

**Unresolved Alternatives:**  
- If **a** is false but **b** (train) and **e** (first visit) are true, the hotel might be **Yunbo Hotel** (untested in this case).  
- If **c** (three nights), **d** (arrival ≥22:00), or **f** (≥2 people) are true, the hotel could be **Hechuan Hotel** (untested).  
- The default (**Qinglan Hotel**) applies only if all three conditions are false.  

**Guidance:**  
Prioritize **a** first. If **a** is true, select **Songting Hotel**. Otherwise, evaluate **b** and **e** next. If unresolved, default to **Qinglan Hotel**.
</trajectory_skill>

<trajectory_skill id="H04">


The example input involves a lead guest traveling alone (f = false), first visit (e = true), arriving by train (b = true), and staying for two nights (c = false). Evaluating the conditions in order:  
- **a** (meeting before 09:00) is false.  
- **b** (train arrival) is true, so the hotel is determined by this condition.  

The rule for **b** (train arrival) implies the hotel must align with the lead guest’s intercity leg. Since the stay is two nights (c = false) and arrival is at 20:30 (d = false), the hotel must satisfy **b**’s criteria. The correct hotel is **Yunbo Hotel**, as it is the only option associated with train-based selection.  

**Skill**:  
If the lead guest arrives by **train** (b = true), the hotel is **Yunbo Hotel**.  
**Unresolved Alternative**: If the train’s arrival time or stay duration changes, the selection might vary, but the train-based rule remains valid.  

**Label**: Yunbo Hotel
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:** When the lead guest travels by train (condition b is true), the hotel is **Yunbo Hotel**.  

**Explanation:**  
In the provided example, the lead guest's transport is a high-speed train (condition b is true). The three conditions are evaluated in order:  
1. **Condition a** (meeting before 09:00) is false (meeting starts at 08:30).  
2. **Condition b** (train) is true, so the hotel is selected based on this rule.  
3. **Condition c** (three nights) is true but is not the first valid condition.  

The rule for condition b (train) maps to **Yunbo Hotel** in this case.  

**Unresolved Alternatives:**  
- If condition d (arrival at or after 22:00) is true, another hotel might be selected.  
- The default (e.g., Qinglan Hotel) applies only if all three conditions are false.  

**Instance-Specific Guidance:**  
- For train travel, **Yunbo Hotel** is the correct choice.  
- Verify that the lead guest’s first visit (e) and group size (f) align with the conditions.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill:**  
The correct hotel is determined by the lead guest's first visit (e) and arrival after 22:00 (d). If both are true, the hotel is **Hechuan Hotel**.  

**Reasoning:**  
- **e** (first visit) is true.  
- **d** (arrival at 22:30, after 22:00) is true.  
- **b** (train) is false (flight).  
- **c** (three nights) is false (two nights).  
- **a** (meeting before 09:00) is false (09:30).  
- **f** (two people) is true.  

Since **d** is the first true condition, the hotel must align with arrival after 22:00 and first visit. **Hechuan Hotel** is the only option that fits this scenario.  

**Unresolved Alternative:**  
If **d** were false (e.g., arrival at 21:59), the default would apply, but the current conditions clearly trigger **d**.  

**Label:** Hechuan Hotel
</trajectory_skill>

<trajectory_skill id="H11">


**Skill:** When the lead guest's final intercity leg is a train (condition b is true), the required hotel is **Yunbo Hotel**.  

**Established:**  
- The lead guest's final intercity leg is a high-speed train (b = true), triggering condition b.  
- The first true condition (b) determines the hotel selection, leading to **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- If condition c (three consecutive nights) is true and b is false, the hotel might differ (e.g., Hechuan Hotel).  
- If the arrival time is after 22:00 (d = true) and b is false, the hotel could vary (e.g., Qinglan Hotel).  

**Supporting Trajectory ID:** H11.  

**Guidance:** Prioritize condition b (train travel) over others when true. If unresolved, default to the hotel associated with d (arrival after 22:00) or other conditions.
</trajectory_skill>