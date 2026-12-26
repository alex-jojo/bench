---
name: CO-co07-h19
description: |
  The observations establish that when a path starts with `sdk/src/payments/` (condition a), the team is **@example/payments**, overriding other potential conditions like `generated` (c) or `models` (e). The incorrect submission of `@example/quality` for the path `sdk/src/payments/v1/generated/models/refund.ts` confirms that condition a takes precedence.
---

The observations establish that when a path starts with `sdk/src/payments/` (condition a), the team is **@example/payments**, overriding other potential conditions like `generated` (c) or `models` (e). The incorrect submission of `@example/quality` for the path `sdk/src/payments/v1/generated/models/refund.ts` confirms that condition a takes precedence. 

**Instance-specific guidance**:  
- **Condition a** (payments directory immediately after `sdk/src/` or `sdk/tests/`) is the highest priority.  
- **Condition c** (presence of `generated`) or **e** (presence of `models`) do not override condition a.  
- **Unresolved alternative**: If a path contains both `payments` and `generated`, condition a still applies first.  

**Skill for future cases**:  
When a path begins with `sdk/src/payments/`, the team is **@example/payments**, regardless of deeper directories like `generated` or `models`. Feedback ruling out `@example/quality` reinforces this rule.
