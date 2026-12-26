---
name: state-prediction-r04-h07
description: |
  Skill: Button Press Effects on Track Connectivity with Relationship Classification
---

### Skill: Button Press Effects on Track Connectivity with Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles the AB track. If AB is absent, it is added; if present, removed.  
- **K2 (CD):** Toggles the CD track. If CD is absent, it is added; if present, removed.  
- **K3 (BE):** Toggles the BE track. If BE is absent, it is added; if present, removed.  

**Applicability:**  
These rules apply to all button presses in this instance. For example:  
- In **trajectory H07**, pressing **K2** (CD) added CD in **step 3** (before: `["AB","AD","CE"]`, after: `["AB","AD","CD","CE"]`).  
- Pressing **K3** (BE) removed BE in **step 2** (before: `["AB","AD","BE","CE"]`, after: `["AB","AD","CE"]`).  

**Unresolved Cases:**  
- **Step 1 of H07** shows pressing **K2** (CD) resulted in the removal of **BD** (before: `["AB","AD","BD","BE","CE"]`, after: `["AB","AD","BE","CE"]`). This contradicts the expected behavior of toggling only CD. The data may contain an error, or there could be an untested possibility that button presses indirectly affect unrelated tracks (e.g., via cascading removals).  

**Citations:**  
- **Step 3 (H07):** Confirms K2 toggles CD.  
- **Step 2 (H07):** Confirms K3 toggles BE.  
- **Step 1 (H07):** Indicates an inconsistency in K2's effect, suggesting unresolved ambiguity.  

**Conclusion:**  
The rules for K1, K2, and K3 are validated in some cases but require further testing to resolve discrepancies like the unexpected removal of BD in step 1.

[reuse skill: track-relationship-classifier | when: before button press | provides: track relationship classification]

## Workflow
1. **Classify Relationship**: Use the track-relationship-classifier to determine the current relationship (direct/indirect/disconnected) of the button's assigned pair based on the map state before the press.
2. **Apply Toggle Rule**: Toggle the track for the button's assigned pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).
3. **Update State**: Record the new track configuration after the toggle.

## Verification
- Confirm the classifier correctly identifies the relationship before the toggle.
- Validate that the toggle only affects the specified track (e.g., K2 should only affect CD, not BD).
- Ensure the new state matches expected outcomes from trajectory examples.

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press.
- Toggles only affect the button's assigned track (e.g., K2 only affects CD).
- Unresolved inconsistencies (e.g., BD removal in step 1) require further investigation.
