---
name: multi-select-ol04-r02
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Conditions (from trajectory R02):**  
- All sections **a–f** were included in the draft, with fields populated from the work order's reference data.  
- The work order had `support_requested: true` and `cross_city_move: false`, yet **section e** (relocation contact/deadline) was included.  
- The work order had `normally_remote: true` and `company_equipment: true`, but no sections explicitly tied to these flags were present in the draft.  

**Supported Rules:**  
1. **Sections are included if their fields are present in the work order's reference data**, regardless of flag values.  
   - Example: Section **e** (relocation contact/deadline) was included despite `cross_city_move: false`, because the reference data included `relocation_contact` and `relocation_deadline`.  
   - This suggests that **the presence of fields in the reference data, not flags, determines section inclusion**.  

2. **No explicit dependency on flags** was observed for sections **a–f** in this case.  
   - For example, `company_equipment: true` did not trigger a section about equipment issuance, and `normally_remote: true` did not trigger a remote-work section.  

**Unresolved Alternatives:**  
- **Untested possibilities**:  
  - Whether flags like `company_equipment` or `normally_remote` trigger additional sections not present in this example (e.g., equipment details, remote-work policies).  
  - Whether `cross_city_move: false` would exclude section **e** if `support_requested: false`.  
- **Evidence ruling out**:  
  - The inclusion of section **e** despite `cross_city_move: false` rules out the hypothesis that `cross_city_move` alone determines relocation section inclusion.  

**Conclusion:**  
This instance supports the rule that **sections are included if their fields are present in the reference data**, with no direct dependency on the flags observed. Alternative explanations (e.g., flag-based rules) remain untested and require further evidence.  

---  
**Citations**:  
- Trajectory R02: `support_requested: true`, `cross_city_move: false`, and section **e** included.  
- Trajectory R02: `company_equipment: true`, `normally_remote: true`, but no sections tied to these flags.
