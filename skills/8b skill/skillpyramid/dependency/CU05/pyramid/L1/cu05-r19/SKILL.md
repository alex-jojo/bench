---
name: dependency-cu05-cu05-r19
description: |
  Installs text components with dependency sequence via reusable core process
---

### Provisional Skill: Text Installation Sequence  
**Purpose**  
Installs text-related components using a validated base sequence to achieve `text_ready`, delegating component installation to a reusable core process.

**When to Use**  
When `text_ready` is required as a prerequisite for export, layout, preview, print, or screen workflows, with `runtime_ready` available from starting stock.

**Inputs / Expected Context**  
- `runtime_ready` must be present from starting stock  
- No prior installations of glyph, font, or text components  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime_ready available | provides: text_ready]  
   - Leverages validated sequence (runtime → glyph → font → text)  
   - Ensures dependency satisfaction for downstream tasks  

**Verification**  
Confirm `text_ready` appears in `available_outputs` after execution, with no prerequisite violations.

**Constraints / Guardrails**  
- Must use exact base sequence; reordering voids the image  
- Each installation step consumes 1 work unit  
- No redundant component installations allowed  

**Output**  
Provides `text_ready` as final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
