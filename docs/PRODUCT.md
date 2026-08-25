# AuthorIZE Public Product Specification

> **PUBLIC REPOSITORY — CONFIDENTIAL IMPLEMENTATION DETAILS EXCLUDED.** Do not add customer data, secrets, proprietary algorithms, private partner strategy, or other confidential MetaKnews LLC material to this file.


## Product identity

**AuthorIZE™** = **Author Identity · Zero-loss · Database**  
**AuthorIZED™** = **Author Identity · Zero-loss · Database**

The wordplay is useful only if the product earns it. The data model must preserve provenance, and publication must support meaningful disclosure.

## Problem

Existing systems divide the workflow:

- word processors manage current text,
- source-control systems manage technical revisions,
- prompt logs capture only fragments of artificial-intelligence interaction,
- editorial tools manage comments,
- publishing services begin near the end,
- portfolios show claims after the fact.

AuthorIZE makes the *contribution graph* first-class.

## Differentiator

Prompt provenance is native.

A prompt is neither hidden telemetry nor automatically declared legal authorship. It is a contribution event that can be:

- recorded,
- attributed,
- linked to an artifact version,
- disclosed,
- attested,
- exported,
- and evaluated separately from copyright ownership.

## Primary entities

```text
Work
 ├── Artifact
 │    └── Revision
 ├── Contributor
 ├── [AC] Contribution Event
 ├── Attestation
 ├── Editorial Gate
 ├── Edition
 ├── Release
 └── Portfolio Record
```

## Artificial intelligence

Artificial-intelligence assistance can operate in bounded roles:

- co-author candidate generator
- critic
- structural editor
- proofreader
- grammar/style assistant
- metadata assistant
- accessibility checker
- publication checklist agent

A software agent's action must be identifiable as software-agent activity. Human approval remains explicit for publication gates.

## Publishing service

MetaKnews LLC can separately offer publishing services to eligible customers using AuthorIZE. Product access does not itself guarantee acceptance for publication; publishing contracts, content standards, rights representations, pricing, production feasibility, and distribution requirements still apply.
