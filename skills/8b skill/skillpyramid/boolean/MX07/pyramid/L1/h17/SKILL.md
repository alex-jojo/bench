---
name: mx-mx07-h17
description: |
  Delegates explicit urgent request detection to dedicated skill for P0 priority trigger
---

### Skill:  
[reuse skill: detect-explicit-urgent-request | when: explicit urgent request detected | provides: P0 priority trigger]

### Observations:  
- **H17** now delegates urgent request check to `detect-explicit-urgent-request`  
- Maintains original priority evaluation workflow with P0 trigger integration  

### Purpose
Delegates explicit urgent request detection to a dedicated skill while maintaining priority evaluation workflow.

### When to Use
- When evaluating email priority and needing to check for explicit urgent requests
- As part of priority evaluation workflows that include multiple condition checks

### Inputs / Expected Context
- Email content for urgent request analysis
- Priority evaluation context from organizational policies

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request detected | provides: P0 priority trigger]
2. If urgent request detected (f = true), proceed with P0 priority assignment
3. If no urgent request, continue evaluating other priority conditions (a, b, c, d, e)

### Verification
- Confirm P0 assignment when urgent request detection returns true
- Validate continuation to other conditions when no urgent request is found

### Constraints / Guardrails
- Only handles explicit urgent request detection (fact f)
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Maintains original priority evaluation workflow structure

### Output
- Priority level P0 when explicit urgent request (f) is detected
- Continues to other priority conditions when no urgent request indicators are found
