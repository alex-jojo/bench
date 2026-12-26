---
name: sequential-dependency-chain
description: |
  Abstract pattern for installing prerequisite components in sequence to achieve a target output
---

### Skill: Sequential Dependency Chain for Multi-Component Installation

**Purpose**  
Provides a reusable pattern for installing prerequisite components in a defined sequence before achieving a target output, ensuring dependencies are resolved incrementally.

**When to Use**  
- When a target output (e.g., `export_ready`, `pdf_ready`, `print_ready`, `screen_ready`) requires multiple prerequisite components to be installed sequentially.  
- When components are supplier-locked and must be installed in a specific order to avoid voiding the image.  

**Inputs / Expected Context**  
- A list of prerequisite components (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `raster`) that must be installed before the target output.  
- A target component (e.g., `export`, `pdf`, `print`, `screen`) requiring the prerequisites.  
- Available work units for installation steps.  

**Workflow**  
1. **Prerequisite Installation**: Install each prerequisite component sequentially, ensuring no component is skipped or duplicated.  
2. **Dependency Validation**: Verify that each installed component is available in `available_outputs` before proceeding to the next step.  
3. **Target Installation**: Install the target component only after all prerequisites are confirmed.  
4. **Submission**: Submit the work order only when the target output is ready and no prerequisites are missing.  

**Verification**  
- Confirm all prerequisite components are installed and present in `available_outputs`.  
- Validate the target output is produced after the final prerequisite installation.  
- Ensure no work units are exhausted during the installation sequence.  

**Constraints / Guardrails**  
- **Single-Use Installation**: Installing a component that is already ready or missing prerequisites permanently voids the image.  
- **Dependency Order**: Prerequisites must be installed in the correct sequence; reordering independent installations may still succeed but is not guaranteed.  
- **Work Unit Limits**: Each installation consumes one work unit; insufficient units may prevent completing the sequence.  

**Output**  
- The target output (e.g., `export_ready`, `pdf_ready`, `print_ready`, `screen_ready`) becomes available in `available_outputs` after all prerequisites are installed.
