---
name: hierarchical-email-priority-rule-system
description: |
  **Abstract Skill:**
---

Define a structured hierarchy for email priority assignment where P0-P3 are determined by evaluating three ordered conditions in sequence, with higher-priority conditions overriding lower ones.  

# Hierarchical Email Priority Rule System  

## Purpose  
Establish a standardized framework for evaluating email urgency based on a strict priority hierarchy of conditions: service failure, business impact/deadline, and executive/urgent request.  

## When to Use  
When designing or analyzing systems for email prioritization that require a clear, rule-based hierarchy to resolve conflicts between urgency indicators.  

## Inputs / Expected Context  
- A predefined set of conditions:  
  - **Condition 1 (P0):** Service failure (a)  
  - **Condition 2 (P1):** Business impact with no workaround (b AND c) OR deadline (d)  
  - **Condition 3 (P2):** Executive sender with urgent request (e AND f)  
- A default (P3) for cases where no conditions apply.  

## Workflow  
1. **Evaluate Condition 1 (P0):**  
   - If **a** (service failure) is true → Assign **P0**.  
2. **Evaluate Condition 2 (P1):**  
   - If **(b AND c)** or **d** (deadline) is true → Assign **P1**.  
3. **Evaluate Condition 3 (P2):**  
   - If **(e AND f)** (executive sender + urgent request) is true → Assign **P2**.  
4. **Default (P3):**  
   - If no conditions apply → Assign **P3**.  

## Verification  
- Confirm conditions are evaluated **strictly in sequence**.  
- Ensure **no higher-priority condition** is unmet before applying a lower one.  
- Validate that the assigned priority matches the **first true condition** in the hierarchy.  

## Constraints / Guardrails  
- **Condition precedence:** Lower-numbered conditions override higher-numbered ones.  
- **Deadline (d) alone** is sufficient for **P1**.  
- **Executive sender (e)** **without** urgent request (f) does **not** trigger **P2**.  
- **Service failure (a)** takes precedence over all other conditions.  

## Output  
A high-level rule framework that decomposes into specific implementations (e.g., MX-mx07-h01, MX-mx07-h02, etc.) for handling edge cases, deadlines, executive requests, and combinations of conditions.  

## Composed Skills  
- [reuse skill: condition-based-email-priority-assignment | when: defining the core hierarchy | provides: P0-P3 assignment logic]  
- [reuse skill: MX-mx07-h01 | when: executive sender without urgency | provides: P1 assignment]  
- [reuse skill: MX-mx07-h02 | when: executive + urgent + deadline | provides: P0 assignment]  
- [reuse skill: MX-mx07-h03 | when: executive + urgent | provides: P0 assignment]  
- [reuse skill: MX-mx07-h04 | when: deadline + no workaround | provides: P1 assignment]  
- [reuse skill: MX-mx07-h05 | when: business impact + no workaround | provides: P1 assignment]  
- [reuse skill: MX-mx07-h06 | when: deadline + no workaround | provides: P0 assignment]  
- [reuse skill: MX-mx07-h07 | when: deadline + executive + urgent | provides: P3 assignment]  
- [reuse skill: MX-mx07-h08 | when: business impact + deadline | provides: P1 assignment]  
- [reuse skill: MX-mx07-h09 | when: service failure + business impact + no workaround + urgent | provides: P2 assignment]  
- [reuse skill: MX-mx07-h10 | when: business impact + workaround | provides: P1 assignment]  
- [reuse skill: MX-mx07-h11 | when: executive + non-urgent + service failure | provides: P2 assignment]  
- [reuse skill: MX-mx07-h12 | when: urgent request + no deadline | provides: P2 assignment]  
- [reuse skill: MX-mx07-h13 | when: deadline + urgent request | provides: P0 assignment]  
- [reuse skill: MX-mx07-h14 | when: business impact + no workaround | provides: P1 assignment]  
- [reuse skill: MX-mx07-h15 | when: executive + deadline + no impact | provides: P3 assignment]  
- [reuse skill: MX-mx07-h16 | when: deadline + business impact | provides: P2 assignment]  
- [reuse skill: MX-mx07-h17 | when: urgent + no workaround | provides: P0 assignment]  
- [reuse skill: MX-mx07-h18 | when: business impact + no workaround | provides: P1 assignment]  
- [reuse skill: MX-mx07-h19 | when: executive + no higher conditions | provides: P1 assignment]  
- [reuse skill: MX-mx07-h20 | when: deadline + executive + urgent | provides: P1 assignment]
