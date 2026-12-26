---
name: dependency-cu04-cu04-r18
description: |
  Provisional Skill: Screen Installation Dependency (delegates to shared installation process)
---

# Provisional Skill: Screen Installation Dependency  

## Purpose  
Delegate screen installation to the shared dependency-chain-installation-process for prerequisite validation and sequential execution.  

## When to Use  
- When installing `Screen` component requiring `runtime_ready` as a prerequisite  
- Before attempting installation with potential dependency conflicts  

## Inputs / Expected Context  
- `runtime_ready` confirmed via shared process inspection  
- Required output: `screen_ready`  

## Workflow  
1. [reuse skill: dependency-chain-installation-process | when: prerequisite validation needed | provides: sequential component installation]  
2. Confirm `runtime_ready` is available via shared process inspection  
3. Submit via shared process when `screen_ready` is achieved  

## Verification  
- Confirm `episode_completed_operations` includes `install_screen` after prerequisite validation  
- Ensure `submit_installation` is called only when `screen_ready` is explicitly available via shared process  

## Constraints / Guardrails  
- Rely on shared process to block installations with unmet prerequisites  
- Submit only when `screen_ready` is confirmed via shared process  

## Output  
- Valid work image with `screen_ready` achieved through shared installation process
