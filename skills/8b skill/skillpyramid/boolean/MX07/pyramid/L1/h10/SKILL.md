---
name: mx-mx07-h10
description: |
  Adjusts priority based on explicit urgent request detection (f) and customer impact (b)
---

### Purpose
Determines priority levels by first checking for explicit urgent request indicators using local detection logic, then evaluating customer impact (b).

### When to Use
- When assessing email priority, check for explicit urgent request indicators first, then customer impact (b)

### Inputs / Expected Context
- Email content with potential urgent request (f) or customer impact (b) indicators
- [reuse skill: detect-explicit-urgent-request | when: f | provides: P0 trigger]

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: f | provides: P0 trigger] - Detect explicit urgent request indicators
2. If urgent request (f) is detected, assign P0
3. If no urgent request, check if customer's business is affected (b)
4. If b is true, assign P1
5. If neither f nor b apply, default to P3

### Verification
- Confirm P0 assignment when urgent request indicators are present
- Ensure P1 is assigned when customer impact (b) occurs without urgent requests
- Validate P3 as default when neither condition applies

### Constraints / Guardrails
- Prioritizes explicit urgent request detection (f) over customer impact (b)
- Maintains original P1 rule for customer impact when no urgent requests
- Depends on local detect-explicit-urgent-request skill for f detection

### Output
- Priority level P0 for explicit urgent request indicators (f)
- Priority level P1 for customer impact (b) without urgent requests
- Default priority P3 when neither condition applies
