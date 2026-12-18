---
name: dependency-cu07-cu07-r18
description: |
  Installs screen_ready after validating prerequisite sequence via reusable workflow
---

### Provisional Skill: Screen Installation Prerequisites  
**Purpose**  
Installs `screen_ready` only after validating the prerequisite sequence using a reusable workflow.  

**When to Use**  
Use this skill when installing `screen_ready` and ensuring all required components are installed in the correct sequence.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: install prerequisites | provides: glyph→font→text→layout→raster→pdf→export sequence]  
2. Install `screen` to produce `screen_ready`.  

**Verification**  
- Confirm `sequential-prerequisite-installation` completes successfully.  
- Ensure `screen_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- The prerequisite sequence must be completed before installing `screen_ready`.  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- All prerequisites installed via reusable workflow, leading to `screen_ready` as the final output.
