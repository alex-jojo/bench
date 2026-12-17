

### Reusable Skill: Core-Assembly Workflow with Prerequisite Checks

**Supported Rules:**
1. **Prerequisite-Driven Processing:**  
   - Use `inspect` first to identify available outputs and missing prerequisites.  
   - For tools requiring prior outputs (e.g., `form_core` depends on `treat_core`), ensure prerequisites are met before invoking the tool.  
   - Example: `form_core` requires `treat_core` (observed in R02, R05, R10).

2. **Sequential Tool Invocation:**  
   - For product delivery (e.g., R08, R10), follow:  
     `treat_core` → `form_core` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
   - For simpler outputs (e.g., R01, R03), directly invoke the tool if prerequisites are already met (e.g., `treat_core` in R01, `activate_joint` in R03).

3. **Inspection-Driven Submission:**  
   - After producing the required output, use `inspect` to confirm availability.  
   - Submit via `finish_work_order` for local targets or `deliver` for delivery orders.  
   - Avoid premature submission (e.g., R18, R19 failed due to missing steps).

4. **Error Handling:**  
   - If a tool fails due to missing prerequisites (e.g., R11, R12), skip the tool and re-evaluate available outputs.  
   - Preserve unresolved cases where multiple tools could fit (e.g., `shape_joint` might require `activate_joint` or `form_core` depending on context).

**Unresolved Cases:**  
- **Order Dependency Ambiguity:** Some workflows (e.g., R05, R10) require assembling multiple components, but the exact sequence of tools (e.g., `calibrate_bench` vs. `tune_unit`) may vary based on hidden rules.  
- **Product-Specific Rules:** Delivery orders (e.g., R08) require additional steps like packaging, which are not explicitly tied to core assembly in the tool descriptions.  

**Applicability:**  
This skill applies to work orders requiring core processing, assembly, or delivery. It prioritizes prerequisite checks, sequential tool use, and submission based on target type, ensuring minimal calls and avoiding irreversible failures.