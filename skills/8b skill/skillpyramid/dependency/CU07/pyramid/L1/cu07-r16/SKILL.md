---
name: dependency-cu07-cu07-r16
description: |
  Prioritizes raster installation through shared prerequisite sequence
---

### Provisional Skill: Raster Installation as a Prerequisite

**Purpose**  
Ensures `raster_ready` is installed via a validated prerequisite sequence before final output.

**When to Use**  
Use this skill when `raster_ready` is required as a foundational output, and `runtime_ready` is present in starting stock.

**Inputs / Expected Context**  
- `runtime_ready` must be present in starting stock  
- No other components are pre-installed  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: raster dependency required | provides: full prerequisite sequence]  
2. Confirm `raster_ready` is produced as the fifth component in the sequence  

**Verification**  
- Validate `raster_ready` appears as the fifth output in the installation sequence  
- Ensure no steps are skipped or reordered in the sequence  

**Constraints / Guardrails**  
- Must use the full prerequisite sequence from the shared skill  
- Cannot install components outside the sequence  
- Work units must cover all installation steps  

**Output**  
- `raster_ready` as the fifth component in the sequence, ensuring dependency readiness for downstream tasks
