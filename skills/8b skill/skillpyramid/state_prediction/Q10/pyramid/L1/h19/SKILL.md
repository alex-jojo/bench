---
name: state-prediction-q10-h19
description: |
  Skill: Delegate position case detection and rearrangement to shared skill
---

### Skill: Apply Key-Specific Rearrangement Rules

**Purpose**  
Delegate position case detection and key-specific rearrangement to the shared position-case-detection-and-rearrangement skill.

**When to Use**  
- When applying color-specific rearrangement rules for K1, K2, or K3  
- After detecting the position case (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the key's color  

**Inputs / Expected Context**  
- Current queue of six cards with distinct IDs  
- Target key (K1, K2, or K3)  

**Workflow**  
1. **Detect Position Case**:  
   [reuse skill: position-case-detection-and-rearrangement | when: determine case | provides: position case (BOTH_LEFT/SPLIT/BOTH_RIGHT) and rearranged queue]  

**Verification**  
- Confirm the new queue matches expected transformations from recorded examples  
- Ensure consistency with the shared position case detection logic  

**Constraints / Guardrails**  
- Rules for BOTH_LEFT/BOTH_RIGHT cases remain untested and require further observation  
- The same key and case always use the same rule within an instance  
- Reuse of shared detection logic ensures consistency across skills  

**Output**  
- Updated queue after applying key-specific rearrangement rules for the detected case
