# Public Architecture

> **PUBLIC REPOSITORY — CONFIDENTIAL IMPLEMENTATION DETAILS EXCLUDED.** Do not add customer data, secrets, proprietary algorithms, private partner strategy, or other confidential MetaKnews LLC material to this file.


```text
                    AUTHORIZE
                       │
       ┌───────────────┼────────────────┐
       │               │                │
   Manuscript       Provenance       Publishing
       │               │                │
    revisions        [AC] events      editions
    comments         prompts          metadata
    suggestions      edits            identifiers
    approvals        reviews          proofs
       │               │                │
       └───────────────┼────────────────┘
                       │
                  Contribution Tree
                       │
             ┌─────────┴─────────┐
             │                   │
        Publication          Portfolio/CV
```

CV means **curriculum vitae**.

## Deployment boundaries

Public site:
- product explanation
- demo
- documentation
- sales
- developer onboarding

Application:
- authenticated manuscripts
- collaboration
- provenance
- editorial workflow
- export/rendering

Private platform services:
- verification logic
- confidential evidence policies
- abuse/fraud controls
- commercial integrations
- unpublished algorithms
