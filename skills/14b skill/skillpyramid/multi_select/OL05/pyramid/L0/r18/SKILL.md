---
name: multi-select-ol05-r18
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When `normally_remote` is true, section x (referral code) is not required.**  

#### Observations:  
- In trajectory **R18**, the employee had `normally_remote: true`.  
- Section **x** was written with correct fields (`referral_code: "REF-8563"`), but the step reward was **0**, indicating the section was **unneeded** under these conditions.  
- The final draft included section x, but the task failed, suggesting **unneeded sections** (like x) invalidate the letter even if fields are correct.  

#### Inclusion/Exclusion Rules:  
- **Excluded**: Section x is **not required** when `normally_remote` is true (evidence: reward 0 for x in R18).  
- **Untested**: Whether other sections (e.g., equipment, training) are required based on `company_equipment: true` or `cohort_training: false` (no evidence in this case).  

#### Unresolved Alternatives:  
- The policy may require **other sections** (e.g., equipment details) when `company_equipment: true`, but this was not tested in R18 (no such section was written).  
- The failure in R18 could also stem from **missing required sections** (e.g., no section for equipment), but this is not confirmed by the data.  

**Caveat**: A single example cannot establish always/never rules. This skill applies only to the observed condition (`normally_remote: true`).
