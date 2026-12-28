---
name: sequential-dependency-management
description: |
  **Abstract Skill: Sequential Dependency Management**
---

**Abstract Skill:**  
A higher-level pattern for managing dependencies through ordered component installation, ensuring prerequisites are met before final output.

**Purpose**  
To guide the systematic installation of components in a defined sequence to satisfy dependencies and achieve required outputs, avoiding irreversible failures.

**When to Use**  
When a task requires installing components in a specific order to fulfill prerequisites, ensuring all necessary steps are completed before submission.

**Inputs / Expected Context**  
- Required output(s) to be achieved.  
- List of components with defined installation order.  
- Available outputs and remaining resources.  

**Workflow**  
1. **Inspect** current state to identify missing components and prerequisites.  
2. **Install components** in the specified sequence, ensuring each step depends on prior installations.  
3. **Validate** availability of required outputs after each installation.  
4. **Submit** only when all requested outputs are ready, adhering to the "submit when every requested output is ready" rule.  

**Verification**  
- Confirm all required outputs are marked as ready in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

**Constraints / Guardrails**  
- Install components only if prerequisites are met.  
- Do not reinstall already ready components.  
- Submit only after all required outputs are satisfied.  

**Output**  
A reusable capability for managing component dependencies through sequential installation, ensuring tasks are completed without voiding the image.
