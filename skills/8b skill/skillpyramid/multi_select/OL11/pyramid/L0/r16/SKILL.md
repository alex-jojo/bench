---
name: multi-select-ol11-r16
description: |
  Provisional Skill: Section Inclusion Based on Cross-City Move and Exact Field Values
---

### Provisional Skill: Section Inclusion Based on Cross-City Move and Exact Field Values  
**Established:**  
- When `cross_city_move` is **true**, section **e** (relocation details) is required. This is evidenced by the inclusion of section e in the draft, despite the incorrect `relocation_contact` field (Chris Lane vs. Jo Vale in the reference). The policy mandates that sections are included based on attributes, and cross-city moves trigger relocation-related sections.  
- The **exact field values** from the reference sheet must be used. The error in section e’s `relocation_contact` field (wrong name) directly caused the task failure, even though the section was included. This rules out the possibility of using generic or inferred values for fields.  

**Untested Possibility:**  
- Whether `company_equipment` (true in this case) requires additional sections (e.g., section c for equipment details). The draft omitted section c, but this could be due to the policy’s criteria (e.g., equipment details only needed if the employee is not remote or if relocation is involved). This remains unresolved.  

**Ruled Out:**  
- Section e is not optional when `cross_city_move` is true. The draft included it, but the incorrect field value invalidated the task. This confirms that **section inclusion depends on attributes, not just presence**.  
- The `support_requested` flag (false here) does not override the need for relocation sections when `cross_city_move` is true. The draft included section e regardless of this flag.  

**Alternative Explanations:**  
- Section c (equipment details) might be required if `company_equipment` is true, but the policy’s criteria for this are unclear. The absence of section c in the draft could reflect either an untested rule or a correct omission based on other attributes (e.g., `normally_remote`).  
- The incorrect `relocation_contact` field may have been a one-off error, not a systemic issue with the policy. The policy might require strict adherence to reference values, but this could vary by case.  

**Citation:**  
- Trajectory ID R16: Section e was included but failed due to incorrect field value.  
- Policy: Sections are required based on attributes, with exact field values enforced.  
- Historical records: Task success depends on correct field values, not just section inclusion.
