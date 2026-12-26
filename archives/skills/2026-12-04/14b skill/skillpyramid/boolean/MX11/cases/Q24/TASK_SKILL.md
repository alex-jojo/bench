# Email Priority Hierarchical Evaluation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Classify email urgency (P0-P3) based on a structured evaluation of six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a predefined order.  

## Possible Strategies  
Evaluate three conditions in sequence:  
1. **Condition 1 (P0):** Service failure (a) + business impact (b) + no workaround (c) → Assign **P0**.  
2. **Condition 2 (P1):** Deadline (d) OR (business impact + no workaround) OR (executive sender (e) OR urgent request (f)) → Assign **P1**.  
3. **Condition 3 (P2):** Executive sender (e) OR urgent request (f) OR deadline (d) → Assign **P2**.  
4. **Default (P3):** If none of the above conditions are met → Assign **P3**.  

## Retrieved Lessons  
- **email-priority-hierarchical-evaluation:** Confirms the strict hierarchical evaluation of conditions (a-f) to assign priority.  
- **MX-mx11-h08:** Highlights that **e (executive sender)** and **f (urgent request)** together may override lower-priority conditions.  
- **MX-mx11-h11:** Notes that **a (service failure)** alone may not trigger **P0** if **b (business impact)** is false.  

## Execution Checklist  
1. **Identify facts a-f from the email:**  
   - **a (service failure):** Confirmed in the email ("internal processing service has failed").  
   - **b (business affected):** Explicitly false ("customer's work is proceeding normally and is unaffected").  
   - **c (no workaround):** True ("no workaround available").  
   - **d (deadline):** False ("no delivery date or completion deadline").  
   - **e (executive sender):** True ("Chief Operating Officer").  
   - **f (urgent request):** True ("This is urgent. Please act immediately").  

2. **Evaluate conditions in order:**  
   - **Condition 1 (P0):** Requires **a AND b AND c**. **b is false** → **Condition 1 fails**.  
   - **Condition 2 (P1):** Requires **d OR (b AND c) OR (e OR f)**. **e and f are true** → **Condition 2 is true**. Assign **P1**.  

3. **Final Decision:**  
   - **P1** is assigned because **Condition 2** is met (e OR f).  

## Cautions  
- **Order matters:** Lower-priority conditions (P0) must be evaluated before higher ones (P1/P2).  
- **Deadline ambiguity:** A stated deadline always counts, regardless of proximity.  
- **Urgent request (f):** A request to "follow the usual schedule" negates **f**.  
- **Conflicting interpretations:** If **e AND f** are true but **Condition 2** is not met, **Condition 3** (P2) may apply.  

Current observations and environment feedback always override this skill.