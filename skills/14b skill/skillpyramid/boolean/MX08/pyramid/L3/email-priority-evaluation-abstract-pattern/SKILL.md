---
name: email-priority-evaluation-abstract-pattern
description: |
  High-level pattern for determining email priority through sequential evaluation of three hierarchical conditions (a, b, c) with sub-rules for deadlines (d), executive senders (e), and urgency requests (f), assigning P0-P3 based on the first matching rule.
---

# Email Priority Evaluation Abstract Pattern  

## Purpose  
Define a reusable schema for prioritizing emails by sequentially evaluating three core conditions (service failure, business impact, workaround availability) and sub-rules (deadlines, executive senders, urgency requests), with priority labels (P0-P3) determined by the first matching rule.  

## When to Use  
When assessing email urgency based on combinations of service failure (a), business impact (b), workaround availability (c), deadlines (d), executive senders (e), and explicit urgency requests (f), requiring a structured hierarchical evaluation.  

## Inputs / Expected Context  
- Email content with indicators for service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).  

## Workflow  
1. **Condition 1 (P0):** If **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true, assign **P0** immediately. This overrides all other factors.  
2. **Condition 2 (P1/P2):** If any of the following are true:  
   - **d (deadline)** is stated **and** **e (executive sender)** → assign **P1**.  
   - **d (deadline)** is stated **or** **f (urgent request)** is requested **without** higher-priority conditions → assign **P1** or **P2** based on presence of **b** (business impact) or **c** (workaround status).  
   - **e (executive sender)** with **f (urgent request)** but no **d (deadline)** → assign **P2**.  
3. **Condition 3 (P2):** If **b (business impact)** is true **and** **c (no workaround)** is available, assign **P2** regardless of other factors.  
4. **Default (P3):** If none of the above conditions apply, assign **P3**.  

## Verification  
Confirm conditions are evaluated in sequence (a → b → c → d → e → f), and the first matching rule is applied. Ensure **P3** is only used when all conditions fail.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- **P0** takes precedence over all other conditions.  
- **P3** is the fallback only when no higher conditions are met.  
- **Executive sender (e)** and **urgency (f)** influence **P1/P2** but do not override **P0**.  

## Output  
A prioritized label (P0-P3) based on sequential evaluation of conditions and the first matching rule.
