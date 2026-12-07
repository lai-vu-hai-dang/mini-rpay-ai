# Learning Roadmap — mini-rpay-ai

> These are **future** learning stages. Nothing below is implemented yet.
> Implement one stage at a time with your mentor.

## Stage 1 — Architecture & Python Project Structure

- Packages, modules, absolute imports, `__init__.py`.
- `main.py` as composition root; `config.py` for settings.
- Module responsibilities and dependency direction (see `architecture.md`).
- First touch: `app/routes/health.py`, `app/main.py`, `app/config.py`.

## Stage 2 — Fake Integrations & In-Memory State

- `dict`, `dataclass`, type hints, `typing.Protocol`.
- Simple state functions (add / get / remove).
- Files: `app/mocks/fake_telnyx.py`, `app/mocks/fake_rich_pos.py`,
  `app/integrations/*.py`, `app/state/messages.py`, `app/receptionist/tenant.py`.

## Stage 3 — SMS Transport Flow

- FastAPI webhook → SMS channel → background handling.
- Pydantic models for webhook payloads; fake webhook verification.
- Files: `app/routes/telnyx.py`, `app/routes/telnyx_auth.py`,
  `app/channels/sms/service.py`, `app/state/outbox.py`.

## Stage 4 — Receptionist Agent & Tool Calling

- Fake Agent → tools → Fake RICH POS.
- Conversation context, prompts, tool argument validation.
- Files: `app/receptionist/agent.py`, `tools.py`, `context.py`, `prompts.py`,
  `validator.py`, `booking.py`, `app/mocks/fake_agent.py`.

## Stage 5 — Booking Guard & Confirmation

- Offer creation, readback, next-turn confirmation, idempotency.
- Files: `app/receptionist/guards.py`, `templates.py`, `booking.py`,
  `app/state/offers.py`, `app/state/booking_actions.py`.

## Stage 6 — Voice Flow

- Fake Telnyx → Voice WebSocket bridge → Fake Live → delegation → Agent.
- Files: `app/channels/voice/*.py`, `app/mocks/fake_live.py`, `app/state/calls.py`.

## Stage 7 — Async Concurrency & Background Workers

- `async` / `await`, `asyncio` tasks, cancellation, graceful shutdown.
- Outbox delivery and state expiry, started from the app lifespan.
- Files: `app/workers/outbox.py`, `app/workers/expiry.py`, `app/main.py`.

## Stage 8 — Testing & Architecture Review

- pytest, fixtures, using fakes instead of real providers.
- Tests that check architecture boundaries (e.g. receptionist does not import channels).
- Failure scenarios: duplicate webhooks, provider errors, expired offers.
- Files: `tests/`.
