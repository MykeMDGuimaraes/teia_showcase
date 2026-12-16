# Case 02 — Jhon: operational coordination across systems

**Challenge:** support complex human and business operations without turning a personal assistant into an unrestricted superuser.

**Design:** Jhon is the cross-cutting OP0. The runtime integrates context, operational tools and periodic routines; its separate mobile interface supports conversational and operational requests. A typed bridge and autonomy policy distinguish ordinary conversation from requests that require authorization. Receipts and effect evidence provide a place to record what happened instead of relying solely on model narration.

**Engineering evidence:** Python runtime modules for autonomy decisions, operational spine, mobile bridge and effect evidence; an Android client with native voice interfaces and a tested runtime client; CI on the runtime's primary branch passed Python and Node checks on December 16, 2026. The Android app was not exercised on a physical device during the inventory.

**Trade-off:** tool availability does not imply permission to use it. Ambiguous identity or uncertain effect should reduce available actions, rather than silently route the user to a less-controlled tool.

**What is not claimed:** that all interfaces share the same runtime, mobile publication today, or fully autonomous end-to-end delivery.
