---
name: urgent-request-p0
description: |
  Detects explicit urgent requests in emails and assigns P0 priority
---

### Purpose
Identifies explicit urgent request indicators in emails, triggering P0 priority assignment through delegated detection logic.

### When to Use
- When evaluating priority conditions that depend on urgent request detection
- When the email explicitly states urgent action required (fact f = true)

### Inputs / Expected Context
- Email content with potential urgent request indicators (e.g., "urgent", "immediately", "act now")
- Priority evaluation context from organizational policies

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: email content analysis | provides: urgent request detection]
2. If urgent request indicators are present (result = true), assign priority P0
3. If no urgent request indicators are found (result = false), return false to continue evaluating other conditions

### Verification
- Confirm P0 assignment when urgent request wording is present
- Validate false return when no urgent request indicators are found

### Constraints / Guardrails
- Only applies to explicit urgent request indicators (fact f)
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Standalone trigger for P0 priority when f = true

### Output
- Priority level P0 when explicit urgent request (f) is detected
- False result when no urgent request indicators are present
