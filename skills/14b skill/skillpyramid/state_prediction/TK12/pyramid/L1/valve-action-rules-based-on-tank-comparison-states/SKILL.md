---
name: valve-action-rules-based-on-tank-comparison-states
description: |
  Abstract skill defining the schema for valve actions determined by tank comparison states (HIGH, LOW, EQUAL).
---

### Valve Action Rules Based on Tank Comparison States  

**Purpose**  
Define a high-level pattern where valve behavior is determined by comparing the levels of assigned tanks and applying predefined changes based on the comparison result (HIGH, LOW, EQUAL).  

**When to Use**  
Apply when a valve is opened, and its behavior must be determined by comparing the levels of its assigned tanks (e.g., V1 compares A and B, V2 compares B and C, V3 compares C and D).  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D.  
- The specific valve (V1, V2, V3) being opened.  

**Workflow**  
1. Compare the levels of the valve’s assigned tanks (e.g., A vs B for V1).  
2. Determine the comparison state:  
   - **HIGH** (left > right), **LOW** (left < right), or **EQUAL** (left = right).  
3. Apply the valve-specific rule for the observed comparison state.  
4. Update all tank levels simultaneously according to the rule, clamping values to zero if negative.  

**Verification**  
- Confirm that the valve’s action matches the observed rules for the specific comparison state in its lower-level skill.  
- Ensure all tank changes are applied at once, with no intermediate steps.  

**Constraints / Guardrails**  
- Lower-level skills must implement this schema for their assigned valve and comparison states.  
- Changes must be deterministic for tested comparison states; untested states remain undefined.  
- Tank levels must not drop below zero after applying changes.  

**Output**  
A generalized framework for deriving valve actions from tank comparisons, implemented by lower-level skills for specific valves and comparison states.
