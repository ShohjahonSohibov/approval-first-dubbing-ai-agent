# Approval-First Dubbing

A provider-neutral, resumable workflow for translating and dubbing short videos with a human approval gate before publishing.

```mermaid
flowchart LR
  A[Source] --> B[Extract audio]
  B --> C[Speech to text]
  C --> D[Translate]
  D --> E[Text to speech]
  E --> F[Mix and preview]
  F --> G{Human approval}
  G -->|revise| D
  G -->|approve| H[Publish adapter]
```

The public core contains only interfaces and state transitions. Providers, account credentials, cookies, voice IDs, brand playbooks, source media and destination channels stay local.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the complete component boundary and state machine.

## Design rules

- Every step is resumable and idempotent.
- A preview is required before an external publish call.
- Dry-run is the default.
- Provider failures are recorded without losing the source transcript.
- Output metadata records model/provider/version and approval time.

MIT licensed.
