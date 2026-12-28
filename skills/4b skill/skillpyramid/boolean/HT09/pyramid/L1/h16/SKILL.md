---
name: HT-ht09-h16
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the correct hotel is **not** "Songting Hotel". The label must be determined by other conditions or the default.  

**Explanation:**  
In the provided example, **a** is true (meeting at 08:59), but the submitted label ("Songting Hotel") was incorrect. This implies that when **a** is true, the correct hotel is not Songting Hotel. The actual correct label must be determined by **a**'s associated rule (which is not explicitly defined here) or by other conditions.  

**Unresolved Alternatives:**  
- The mapping of **a** to a specific hotel is unknown.  
- The correct label for **a** could be "Yunbo Hotel", "Hechuan Hotel", or "Qinglan Hotel", but this requires further data.  
- The example may involve a rule where **a** excludes Songting Hotel, but this is not explicitly confirmed.  

**Instance-Specific Guidance:**  
- If **a** is true, prioritize checking the rule for **a** (not Songting Hotel).  
- If **a** is false, evaluate the next condition (e.g., **b**, **c**, etc.) in order.  
- If all conditions are false, use the default (unspecified in this case).

# HT-ht09-h16

## Purpose  
Determine the hotel when condition **a** is true, ensuring the correct hotel is not "Songting Hotel" and delegating to specific rules when applicable.

## When to Use  
- When condition **a** is true.  
- When no other conditions (b, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **a** is true.  
- Other conditions (b, c, d, e, f) are evaluated in order if **a** is false.  

## Workflow  
1. Check if condition **a** is true.  
2. If true, ensure the hotel is not "Songting Hotel".  
3. If condition **b** (train arrival) is true, reuse the `select-hechuan-on-train-arrival` skill.  
4. If **a** is false, evaluate subsequent conditions (b, c, d, e, f) in order.  
5. If all conditions are false, use the default (unspecified).  

## Verification  
- Confirm condition **a** is true before applying exclusions.  
- Validate that `select-hechuan-on-train-arrival` is used when **b** is true.  
- Ensure no conflicting rules override the delegation.  

## Constraints / Guardrails  
- Only applies when **a** is true.  
- Overrides other rules if **a** is evaluated first.  
- Delegates to `select-hechuan-on-train-arrival` when **b** is true.  

## Output  
- "Songting Hotel" is excluded if **a** is true.  
- "Hechuan Hotel" is selected if **b** is true and **a** is false.  
- Default value if all conditions are false.  

[reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]
