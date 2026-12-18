---
name: dependency-w06-r20
description: |
  Ensure packaging is completed before delivery using direct tool execution
---

### Packaging Prerequisite for Delivery

**Purpose**  
Verify `package_unit` completion before delivery using direct tool execution.

**When to Use**  
- When delivery requires `package_unit` as a mandatory output.  
- When starting_stock contains all prerequisites for `package_unit`.  

**Inputs / Expected Context**  
- `output:package_unit` must be present in starting_stock or generated via `direct-tool-execution`.  
- Valid for product delivery orders, not local orders.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: packaging is required for delivery | provides: execute package_unit directly]  
2. Confirm `output:package_unit` availability via `inspect` before calling `deliver`.  

**Verification**  
- Check `available_outputs` for `output:package_unit`.  
- Ensure no prerequisite failures in starting_stock.  

**Constraints / Guardrails**  
- Only valid when `package_unit` is explicitly required for delivery.  
- Relies on `direct-tool-execution` to handle prerequisite verification.  
- Cannot bypass inspection requirements independently.  

**Output**  
- Confirmed `package_unit` completion required for delivery acceptance.
