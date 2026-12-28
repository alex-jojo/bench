

if all applicable checks are consistent then decision is approve else request_changes

### Check E (Data processing terms)
- **Applicable when**: data_access = 'personal' or 'anonymous'
- **Conditions**: data_access must be 'personal' or 'anonymous'
- **Decision**: Include in report if applicable

### Check F (Onsite staff credentials)
- **Always applicable**
- **Conditions**: onsite_service = 'true'
- **Decision**: Include in report if applicable

### Check A (Entity identity)
- **Always applicable**
- **Conditions**: No attribute dependency
- **Decision**: Include in report if applicable
