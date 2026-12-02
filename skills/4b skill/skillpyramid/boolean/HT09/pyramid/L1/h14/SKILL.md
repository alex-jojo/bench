---
name: HT-ht09-h14
description: |
  **Skill:**
---

**Skill:**  
The correct hotel is determined by evaluating conditions a-f in priority order. The first true condition dictates the hotel selection. If a is true (meeting before 09:00), the hotel is **Songting Hotel**. If d is true (arrival after 22:00), the hotel is **Hechuan Hotel**. If e is true (first visit), the hotel is **Qinglan Hotel**. If none apply, the default is **Yunbo Hotel**.  

**Observations:**  
- **a = true** (meeting at 08:45 < 09:00).  
- **d = true** (arrival at 00:20 > 22:00).  
- **e = true** (first visit).  
- **b = false** (flight, not train).  
- **c = true** (4 nights).  
- **f = false** (only one person).  

**Analysis:**  
The first true condition is **a**, which triggers the **Songting Hotel**. However, the submitted label **Yunbo Hotel** was incorrect, indicating a conflict in the conditions' evaluation order or mapping. The example's conditions (a, d, e) overlap, but the first true condition (a) should override others. However, the feedback implies the correct answer is not Yunbo, so **Songting Hotel** is the most plausible based on a being true.  

**Unresolved Alternatives:**  
- If conditions a and d both apply, which takes precedence?  
- Does the first true condition (a) override other true conditions (d, e)?  
- The exact mapping of conditions to hotels is not explicitly defined, leading to ambiguity.  

**Instance-Specific Guidance:**  
Prioritize **a** (meeting time) if true, as it is the first condition. If a is false, evaluate **d** (arrival time) or **e** (first visit). The default (Yunbo) is only used if all conditions are false.

# HT-ht09-h14

## Purpose
Determines the hotel based on the first true condition among a, b, c, d, e, f.

## When to Use
- When evaluating hotel selection criteria
- When conditions a-f need to be checked in priority order
- When the first true condition determines the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition]
2. If the first true condition is **a**, select **Songting Hotel**.
3. If the first true condition is **d**, select **Hechuan Hotel**.
4. If the first true condition is **e**, select **Qinglan Hotel**.
5. If no conditions are true, use **Yunbo Hotel** as the default.

## Verification
- Confirm the first true condition is correctly identified
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
