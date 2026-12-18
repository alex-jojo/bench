---
name: mx-mx07-h08
description: |
  Determines priority based on email content, reusing detect-explicit-urgent-request for explicit urgent requests
---

### Purpose
Evaluates email priority by checking for explicit urgent requests, service failures, business impact, deadlines, and executive senders.

### When to Use
- When assessing email priority based on urgency, service impact, deadlines, or sender status

### Inputs / Expected Context
- Email content with potential urgency indicators, service failure reports, business impact confirmation, deadlines, or executive sender information

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: f | provides: P0]  
   Check if the email explicitly states urgent action required (f = true)
2. If urgent request not detected, evaluate:
   a. Check if (a AND b) OR c → assign P0 if true
   b. If not, check d AND (NOT f) → assign P1 if true
   c. If not, check e AND b → assign P2 if true
   d. Default to P3 if none apply

### Verification
- Confirm presence of explicit urgent request wording in the email (for P0)
- Validate other conditions against email content
- Ensure P0 is assigned for urgent requests, P1 for deadlines with no urgent request, etc.

### Constraints / Guardrails
- Only applies to emails with explicit urgency indicators (f = true)
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Maintains original priority mapping logic while delegating urgent request detection to a specialized skill

### Output
- Priority level P0 for explicit urgent requests, P1 for deadlines with no urgent request, P2 for executive senders with business impact, and P3 as default
