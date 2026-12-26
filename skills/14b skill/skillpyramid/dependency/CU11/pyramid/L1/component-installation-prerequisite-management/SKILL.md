---
name: component-installation-prerequisite-management
description: |
  Abstract skill for installing components with dependency-aware sequencing and prerequisite validation
---

### Component Installation with Prerequisite Management  

**Purpose**  
Provide a generalized framework for installing system components while ensuring dependencies are resolved in sequence and submission occurs only when required outputs are confirmed.  

**When to Use**  
Apply this pattern when configuring a system with multiple interdependent components, where installing a component without its prerequisites risks irreversible failure.  

**Inputs / Expected Context**  
- Required output(s) (e.g., `export_ready`, `layout_ready`)  
- Starting stock with no pre-installed components  
- Available work units to execute installations  

**Workflow**  
1. **Inspect** the current image to identify available outputs and remaining resources.  
2. **Sequence installations** based on observed dependencies (e.g., install `runtime` before `glyph`, `font`, or `layout`).  
3. **Validate prerequisites** for each target component using `inspect` before installation.  
4. **Install components** in dependency order, reusing existing outputs to minimize calls.  
5. **Submit** only when all required outputs are confirmed in `available_outputs`.  

**Verification**  
- Confirm all prerequisites for the target component are present in `available_outputs`.  
- Ensure no installation attempts are made on components already ready.  
- Verify submission occurs only after the required output is explicitly confirmed.  

**Constraints / Guardrails**  
- Avoid installing components with unmet prerequisites (risking irreversible image void).  
- Do not reinstall components already present in `available_outputs`.  
- Minimize calls by reusing completed outputs and adhering to dependency order.  

**Output**  
A work image with all required components installed in dependency-compliant order, ready for submission.
