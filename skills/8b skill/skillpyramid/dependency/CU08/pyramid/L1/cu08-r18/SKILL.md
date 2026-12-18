---
name: dependency-cu08-cu08-r18
description: |
  Validates component dependencies using sequential installation
---

### Dependency Validation with Sequential Installation

**Purpose**  
Ensures critical components are installed in the correct order before attempting dependent installations, using a shared atomic sequence.

**When to Use**  
Before installing components with prerequisites (e.g., `screen_ready`, `export_ready`) that depend on the shared component sequence.

**Inputs / Expected Context**  
- Available work units for installation steps  
- No prior installation of the seven shared components  
- Access to the sequential installation skill for dependency validation  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: validate core dependencies | provides: runtime-ready to pdf-ready]  
2. Confirm all seven components are in `available_outputs` via `inspect`  
3. Proceed to install dependent components (e.g., `screen_ready`, `export_ready`) only after verifying the sequence is complete  

**Verification**  
- Check `available_outputs` contains all seven shared components  
- Confirm no missing_processing_prerequisite errors occur during dependent installations  

**Constraints / Guardrails**  
- Strict installation order enforced by the reused skill  
- Missing prerequisites at any step causes irreversible failure  
- Cannot install dependent components without completing the shared sequence  

**Output**  
Validated dependency chain with all core components installed, enabling safe installation of higher-level components
