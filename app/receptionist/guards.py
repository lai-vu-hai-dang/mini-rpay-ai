"""
Confirmation guards.

Responsibilities:
- Enforce the booking confirmation invariant: a booking is committed only
  when the customer explicitly confirms a previously read-back offer
  in a later turn.
- Prevent duplicate bookings (idempotency) together with state.booking_actions.

TODO: Implement during Stage 5.
"""
