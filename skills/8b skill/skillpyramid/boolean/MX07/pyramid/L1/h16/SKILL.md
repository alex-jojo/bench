---
name: mx-mx07-h16
description: |
  Prioritizes email based on urgency, customer impact, and deadlines using explicit urgent request detection
---

### Purpose
Determines email priority by evaluating urgent requests, customer impact, and deadlines in order of precedence.

### When to Use
- When assessing email priority according to organizational policies
- When detecting explicit urgent request indicators via the detect-explicit-urgent-request skill

### Inputs / Expected Context
- Email content with potential urgency indicators (f), customer impact (b), or deadlines (d)
- Access to the detect-explicit-urgent-request skill for urgent request analysis

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: f | provides: P0]  
   - If urgent request indicators are detected (returns true), assign **P0** immediately  
2. If no urgent request indicators are found:  
   - Check if customer's business is affected (**b**) → Assign **P1**  
   - If no customer impact:  
      - Check if deadline (**d**) is stated → Assign **P2**  
      - If no deadline: Assign **P3** as default  

### Verification
- Confirm true return from detect-explicit-urgent-request when urgent request wording is present
- Validate false return when no urgent request indicators are found
- Ensure P0 is assigned for explicit urgent requests
- Verify P1 takes precedence over P2 when customer impact is present

### Constraints / Guardrails
- Explicit urgent request detection (f) overrides all other conditions when present
- Customer impact (b) overrides deadlines (d) when both are present
- Standalone use of detect-explicit-urgent-request ensures consistent P0 assignment for explicit urgency

### Output
- Priority level (P0, P1, P2, or P3) based on urgency, customer impact, and deadlines
