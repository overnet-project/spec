# IRC admission scenarios

Use these vectors with the [relay admission contract](../../../docs/relay.md#spec-resource-admission),
the [naming cases](../../naming/README.md) and the existing
[ordering](../../audit/04-authoritative-order.json) and
[expiry](../../audit/02-grant-expiry.json) cases. The fixture checker
validates structure. A driver must execute the following steps to test
the semantic outcomes.

- Pair `input.cases` with `expected.cases` by unique `id`. Start each
  case independently. Construct real signed events, authenticated sessions,
  verified assignments and trusted clocks for the labels. Use distinct keys,
  grants, IDs and sessions unless a case reuses a label. Input facts are
  test setup. They cannot be asserted by a peer.
- Run **one relay instance A on one listener**. Enable core publication,
  ordinary Nostr notes, the IRC admission profile at `wss://a.example/`
  and ordinary replication at `wss://a.example/copies`. Configure B
  symmetrically. Leave registrar service disabled on both relays. Check
  NIP-11 at each URL. Only the admission URLs advertise admission. Neither
  relay claims registrar. Both accept permitted ordinary publications.
- Use one trusted namespace and network with groups X, Y and Z for three
  different targets. A hosts X and Z, B hosts Y. Each holds permitted
  ordinary copies of the other's events. Use the [bound group IDs](../../../docs/adapters/irc.md#spec-channel-to-group-binding)
  for the labels. Repeat the X/Y cases with roles reversed. Check that
  failure for X leaves Z usable with unchanged rights.
- Unless overridden, submit a new signed `9000` adding Pat to X at A.
  Alice operates X, Bob operates Z. Pat and Bob have no role in X.
  Each actor has a distinct valid grant activated for the intended resource
  unless a case says otherwise. Each action has a valid sequence.
  Case tags show the routing tags in order. For `first-h`, Bob adds Pat
  to Z. For `first-d`, he attempts a delegated topic edit for X. All
  cases start before grant and proof expiry with private data excluded.
- For `admitted`, check exact IDs, receipts and resulting permissions on
  restart as well as the immediate response. For `visible`, test the event
  in replay, live delivery, exact-ID and broad queries, COUNT if supported
  and NIP-77 inventory. Include a limit that an excluded copy would consume.
  Check access denial separately for a restricted reader. Verify the
  [object endpoint](../../../docs/relay.md#spec-derived-object-reads)
  cannot return these records as core state.
- For `continuity.json`, hold the clock at `start` unless advanced. On
  recovery cases with `recover_at` or `reactivate_at`, suspend after the
  original admission, wait through fencing and try to activate the same
  target. Test a new permitted operator edit with the old grant and then
  a fresh session after a successful move.
- For recovery, establish admitted history and a trusted final source
  inventory independently of the data being tested. Inject the specified
  fault. Perform real compaction and reopen the store. A failed commit
  case interrupts *before* commitment. For a lost acknowledgement, interrupt
  *after* commitment. Check that a single retry has exactly one admission
  across both attempts. Never count mere connection success, a missing
  notification or a matching event count as proof of correctness.

[Coexistence and admission](coexistence.json) exercises dispatch and state
isolation. [Continuity](continuity.json) covers the admission boundary,
recovery and transfers.

## [Endpoint and consumer boundaries](boundaries.json)

These cases replace the default publication above. Use the supplied clock
values only for the operations described in each group.

- **Reservation** (`cached-route` through `fresh-path`). In another namespace,
  provision Y on A with X's network, channel, group ID, signer and exact
  URL unless overridden. Suspend X at 199 and stop proof issuance. Trust
  the registrar's maximum and fence all sessions unless stated otherwise.
  In static cases X instead has indefinite trust with no expiry. At
  `fresh_req_at` connect anew as an X reader using the cached route
  (proof expiry 210 for named X). Request `39001` by `d` and try to
  publish Y's signed snapshot to its proposed URL. Check deliveries,
  receipts and effective state at each URL. Use the same listener.
- **Cross-binding replay** (also in `fresh-path`). Keep static X at
  `/` and named Y at `/y` active with the same signer and group ID.
  Run each direction independently with Bob initially an operator only
  at the source. Issue and admit a `39001` listing Bob there with trusted
  local evidence. Republish the exact event at the other path. Check
  that the destination rejects it, records no receipt and never shows
  it in live or replay results. Bob must remain unable to edit that
  group with a valid grant activated there. Repeat after restart.
  The source must still acknowledge the
  original ID without new effects. Separately, remove its issuance
  evidence and verify that recovery fails closed despite the signature.
- **Consumer** (`cold-transfer` through `verified-removal`). Before 199,
  A admits a signed `39001` and then a delegated operator grant to Pat.
  Transfer X at 211 to B with a different key, retaining all original
  evidence. A fresh authorized frontend at B checks Pat's access to
  operator-only data. Where specified, commit a later removal at B.
  For `partial-replay` filter out that removal but deliver the grant and
  `EOSE`. For `stale-view` lose continuity before disclosure. A current
  guarantee covers this reader, decision, complete relevant history and
  assignment through use unless invalidated. Check actual disclosure,
  including after a cache lookup. A new snapshot signed by A must fail.
- **Resolution**. Query a cold program through `naming.resolve` after the
  controller change and again after reactivation. Compare against signed
  activation event IDs. Also try a resolved result without that ID.
- **Metadata**. Alice delegates an allowed `39000` edit. Tombstone X with
  a separate authorized `9002` while leaving the route active. Compare
  the exact receipt and deliveries before and after retry. X is never
  suspended and its proof expires at 210. Use a new sequence and ID for
  the live attempt. In `tombstone-live` the grant is still valid and the
  copy endpoint permits ordinary storage.
- **Join requests**. Pat submits an authorized `9021` to a group accepting
  pending requests, then separately as an existing member in a fresh case.
  Retry the same ID each time. Count requests, admissions and IRC effects.
