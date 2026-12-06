# Architecture

## System boundary

```mermaid
flowchart LR
  M[Source media] --> X[Media extractor]
  X --> A[Audio artifact]
  A --> S[STT adapter]
  S --> T[Translation adapter]
  T --> V[TTS adapter]
  V --> Mix[Audio/video mixer]
  Mix --> P[Preview artifact]
  P --> H{Human approval}
  H -->|revise| T
  H -->|approve| Pub[Publish adapter]
```

## Components

| Component | Responsibility | Durable output |
|---|---|---|
| Job store | Tracks state, provider versions and retries | Job record |
| Extractor | Separates source audio and metadata | Audio artifact |
| STT adapter | Converts speech to timestamped text | Transcript |
| Translation adapter | Produces editable target text | Translation |
| TTS adapter | Produces target-language speech | Voice artifact |
| Mixer | Aligns voice, music and source video | Preview |
| Approval gate | Blocks external publishing until reviewed | Approval event |
| Publisher | Sends only approved output | Publish receipt |

## State machine

```mermaid
stateDiagram-v2
  [*] --> queued
  queued --> transcribed
  transcribed --> translated
  translated --> preview_ready
  preview_ready --> approved
  preview_ready --> translated: revision requested
  approved --> published
  transcribed --> failed
  translated --> failed
  preview_ready --> failed
  failed --> queued: retry
```

## Operational guarantees

- State transitions are monotonic except an explicit revision loop.
- Each step is idempotent by job ID and input hash.
- Provider errors are recorded with retryability.
- Publishing requires an approval event tied to the preview hash.
- Dry-run and local preview work without external publishing credentials.

## Trust boundary

Source media, transcripts and provider responses are untrusted data. Credentials, cookies, voice identifiers, personal account destinations, source libraries and editorial playbooks stay outside the public repository.
