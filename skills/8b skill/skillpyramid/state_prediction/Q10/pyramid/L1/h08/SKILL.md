---
name: state-prediction-q10-h08
description: |
  Skill: Trigger position-case-detection-and-rearrangement for key-specific transformations based on observed trajectory
---

### Skill: Rearrangement Rules Based on Observed Trajectory  

**Purpose**  
Trigger the position-case-detection-and-rearrangement skill to apply key-specific transformations for K1 (G), K2 (B), or K3 (R) based on observed patterns in trajectory H08.  

**When to Use**  
- When executing actions for K1, K2, or K3 in the observed trajectory  
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves  

**Inputs / Expected Context**  
- Current queue of six cards with distinct IDs  
- Target key (K1, K2, or K3) and its associated color (G, B, or R)  
- Predefined rules for key-color combinations (see position-case-detection-and-rearrangement)  

**Workflow**  
1. **Identify Key and Color**: Determine the key (K1, K2, or K3) and its associated color (G, B, or R).  
2. **Trigger Shared Skill**: Delegate to the position-case-detection-and-rearrangement skill to classify the cards as BOTH_LEFT, SPLIT, or BOTH_RIGHT.  
3. **Apply Transformations**: Use the output from the shared skill to update the queue according to the observed trajectory's expected pattern.  

**Verification**  
- Confirm the queue updates align with trajectory H08's expected transformations  
- Ensure the shared skill's output is correctly applied to the queue  

**Constraints / Guardrails**  
- Relies on the position-case-detection-and-rearrangement skill for consistent case classification  
- Unresolved cases (e.g., K2 SPLIT) require additional observations  
- The same key and case always use the same rule within an instance  

**Output**  
- Updated queue after applying key-specific transformations for the detected case  

[reuse skill: position-case-detection-and-rearrangement | when: determining position cases and applying key-specific rules | provides: detects BOTH_LEFT/SPLIT/BOTH_RIGHT and applies transformations]
