# Architecture — mini-rpay-ai

> These diagrams describe the **intended learning architecture**.
> None of these flows are implemented yet; every module is a skeleton with a docstring and `TODO`.

## 1. Layers

| Layer | Package | Role |
|---|---|---|
| Composition root | `app/main.py` | Creates the app, wires all layers, starts/stops workers. |
| Routes | `app/routes/` | Transport boundary. HTTP webhooks + WebSocket. No business rules. |
| Channels | `app/channels/sms`, `app/channels/voice` | Transport-specific orchestration. |
| Receptionist | `app/receptionist/` | Shared AI workflow: agent, tools, booking, guards, tenant, prompts, templates. |
| Integrations | `app/integrations/` | External provider boundary (Telnyx, RICH POS). |
| State | `app/state/` | In-memory state: calls, messages, offers, booking actions, outbox. |
| Workers | `app/workers/` | Background jobs: outbox delivery, expiry. |
| Mocks | `app/mocks/` | Fake Telnyx, fake GPT-Live, fake agent, fake RICH POS. |

## 2. Dependency direction

Dependencies point **one way only**: from transport toward business toward external/state.

```mermaid
flowchart TD
    main[main.py<br/>composition root]
    routes[routes]
    channels[channels<br/>sms / voice]
    receptionist[receptionist]
    integrations[integrations]
    state[state]
    workers[workers]
    mocks[mocks]

    main --> routes
    main --> workers
    main -. wires fakes .-> mocks
    routes --> channels
    channels --> receptionist
    channels --> state
    channels --> integrations
    receptionist --> integrations
    receptionist --> state
    workers --> state
    workers --> integrations
    mocks -. implement .-> integrations
```

Rules:

- `receptionist` never imports `routes` or `channels` (it must stay transport-agnostic).
- `integrations` and `state` never import upward.
- Only `main.py` knows about every layer and decides fake vs. real providers.
- No DI container: wiring is plain Python in `main.py`.

## 3. SMS flow (intended)

```mermaid
sequenceDiagram
    participant T as Fake Telnyx
    participant R as routes/telnyx.py
    participant S as channels/sms/service.py
    participant A as receptionist/agent.py
    participant P as Fake RICH POS
    participant O as state/outbox.py
    participant W as workers/outbox.py

    T->>R: POST SMS webhook
    R->>R: telnyx_auth verify (fake)
    R->>S: delegate event
    R-->>T: 200 OK (fast)
    S->>A: run turn (background)
    A->>P: tool call (availability / booking)
    P-->>A: result
    A-->>S: reply text
    S->>O: enqueue reply
    W->>O: poll pending
    W->>T: send SMS (fake)
```

Key idea: the webhook returns quickly; the conversation is processed in the background and the reply leaves through the outbox.

## 4. Voice flow (intended)

```mermaid
sequenceDiagram
    participant T as Fake Telnyx
    participant R as routes/telnyx.py
    participant C as voice/call.py
    participant B as voice/bridge.py
    participant L as voice/session.py<br/>(Fake GPT-Live)
    participant D as voice/delegation.py
    participant A as receptionist/agent.py

    T->>R: call.initiated webhook
    R->>C: start call (telephony.py answers)
    T->>R: media WebSocket
    R->>B: attach media stream
    B->>L: caller audio
    L-->>B: assistant audio
    L->>D: tool call "ask receptionist"
    D->>A: run turn
    A-->>D: answer
    D-->>L: speak answer
    T->>R: call.hangup
    R->>C: cleanup
```

Key idea: the voice channel handles audio and call lifecycle, but **business decisions are delegated to the same receptionist** used by SMS.

## 5. Booking confirmation invariant

> A booking is committed **only** when the customer explicitly confirms,
> **in a later turn**, an offer that was **previously read back** to them —
> and the same confirmation can never create two bookings.

```mermaid
stateDiagram-v2
    [*] --> NoOffer
    NoOffer --> OfferPending: offer created and read back
    OfferPending --> Booked: next turn explicit yes, guard passes
    OfferPending --> NoOffer: customer declines / changes
    OfferPending --> Expired: workers/expiry
    Booked --> Booked: repeated yes is idempotent
    Expired --> [*]
    Booked --> [*]
```

Responsible modules:

- `receptionist/booking.py` — creates offers, commits bookings.
- `receptionist/guards.py` — enforces readback + next-turn confirmation.
- `receptionist/templates.py` — fixed readback / confirmation text.
- `state/offers.py` — pending offers.
- `state/booking_actions.py` — idempotency record.
- `workers/expiry.py` — expires stale offers.
