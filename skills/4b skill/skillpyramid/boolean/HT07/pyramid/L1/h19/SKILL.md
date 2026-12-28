---
name: HT-ht07-h19
description: |
  **Skill Induction:**
---

**Skill Induction:**  
When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the required hotel is determined via reuse of the condition-based evaluation logic. This skill delegates to the broader hotel selection logic when condition a is true.

**Unresolved Alternatives:**  
- If condition a is false, the hotel selection may depend on other conditions (e.g., train arrival, arrival time, or first visit status).  
- The example does not confirm whether other conditions (e.g., condition d) would also lead to Songting Hotel, but the current evidence only validates the mapping for condition a.  

**Instance-Specific Guidance:**  
- Prioritize condition a first. If true, delegate to the condition evaluation skill.  
- If condition a is false, evaluate subsequent conditions (b, c, d, e, f) in order, but the example does not provide enough data to determine their mappings.

# HT-ht07-h19 - Hotel Selection Rule

## Purpose
Selects the contract hotel based on the lead guest's first meeting time relative to check-in, delegating to the condition evaluation logic when applicable.

## When to Use
When condition a (meeting before 09:00) is true and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Other conditions (b, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. Check if condition a is true (meeting time < 09:00).
2. If true, [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Hotel Selection Logic].
3. If false, defer to subsequent conditions or default.

## Verification
- Confirm meeting time is strictly before 09:00.
- Ensure no higher-priority conditions (b, c, d, e, f) are true.
- Validate hotel selection matches the first true condition or default.

## Constraints / Guardrails
- Only applicable when condition a is true and not overridden by other conditions.
- Preserves original condition evaluation order for conditions b-f.
- Does not conflict with other condition-based hotel selections.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
