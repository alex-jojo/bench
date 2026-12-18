---
name: detect-explicit-urgent-request
description: |
  Identifies explicit urgent request indicators in email content, triggering P0 priority
---

### Purpose
Detects explicit urgent request keywords in email content to trigger P0 priority assignment.

### When to Use
- When evaluating email priority and needing to check for explicit urgent request indicators
- As part of priority evaluation workflows that include multiple condition checks

### Inputs / Expected Context
- Email content for urgent request analysis
- Priority evaluation context from organizational policies

### Workflow
1. Analyze email content for explicit urgent request wording (e.g., "urgent", "immediately", "act now")
2. If urgent request indicators are present, return true to trigger P0 priority
3. If no urgent request indicators are found, return false to continue evaluating other conditions

### Verification
- Confirm true return when urgent request wording is present
- Validate false return when no urgent request indicators are found

### Constraints / Guardrails
- Only applies to explicit urgent request indicators (fact f)
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Standalone trigger for P0 priority when f = true

### Output
- Boolean result indicating presence of explicit urgent request indicators
- Triggers P0 priority assignment when true
