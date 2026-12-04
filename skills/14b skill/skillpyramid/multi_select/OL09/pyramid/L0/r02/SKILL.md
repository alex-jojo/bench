---
name: multi-select-ol09-r02
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Rule:**  
Include **section e** (equipment details) when `company_equipment` is **true**, and exclude **section x** (referral code) when `support_requested` is **false** and `cross_city_move` is **false**.  

**Evidence from Trajectory R02:**  
- The draft included **section x** (`referral_code`) but received a `reward: 0` for that step, indicating it was not required under the current conditions.  
- `company_equipment: true` (equipment issuance required) but **section e** (equipment details) was never written, suggesting it was omitted despite being required.  
- `support_requested: false` and `cross_city_move: false` ruled out relocation-related sections, yet **section x** was added erroneously.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. It is unclear whether `normally_remote: true` or `cohort_training: true` would trigger other sections (e.g., remote work arrangements or training logistics).  
- The absence of `section e` in the final draft may have caused the `task_success: false`, though this is not definitively confirmed by the reward data.  

**Actionable Insight:**  
Always verify required sections against the five attributes, prioritizing explicit flags like `company_equipment` and `support_requested`. Avoid adding sections tied to unmet conditions (e.g., `cross_city_move: false` excludes relocation-related fields).
