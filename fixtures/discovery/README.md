# Discovery Baseline Scenarios

These vectors describe reachability experiments for
[issue #26](https://github.com/overnet-project/spec/issues/26): can a searcher
who starts with stated knowledge find a public record, and what may it conclude
when it cannot? They are semantic scenarios, not claims that any
implementation has passed them. The repository fixture validator checks file
structure; a downstream driver must construct the wire objects and run the
scenarios against real relays.

**Status: exploratory.** Every executable case here uses existing Nostr
mechanisms only (NIP-01 filters, NIP-65 relay lists) and is marked
`exploratory-nostr-baseline`. None of them is a settled Overnet requirement.
They exist to measure what the current mechanisms reach before any Overnet
discovery requirement is written.

## Conventions

The files follow the [audit fixture conventions](../audit/README.md): each
JSON file has `description`, `input`, and `expected`, and input and expected
cases are paired by their unique `id`. The input model is
`discovery-baseline-v1`. Labels such as `A`, `B`, `P1`, `S`, `R1`, and `L1`
stand for distinct relays, keys, and events; a driver constructs complete,
validly signed wire objects.

What is new for discovery is the split between two blocks in each input case:

- `setup` is what the experimenter arranges and the searcher never sees: which
  relays exist, which records each one holds, and the `verify` list of
  preconditions. These are harness-established facts. The driver starts from
  fresh, isolated relay state, loads exactly the listed records, and checks
  every `verify` line independently before the searcher begins. A record
  listed as not held by a relay is established this way, by controlling the
  record set, never by probing for it.
- `start` is everything the searcher `S` knows at the outset: keys, event
  ids, relays, and whether it can authenticate. `S` may use only this and
  what it learns from records it retrieves and verifies.

`steps` gives the queries `S` sends, as NIP-01 filters. The matching
`expected` case lists the `observations` that must reach `S` and the
`outcome` read from them. Each observation carries `searcher_verifies`, the
checks `S` applies to every event in that answer before using it.

## Checks by the searcher

`searcher_verifies` names three checks. They apply to each event a relay
returns for a step, and an observation with no events passes them trivially.

| Check | Meaning |
|---|---|
| `event_id` | The id is the hash NIP-01 defines over the serialized event. |
| `signature` | The signature is valid for that id and the event's public key. |
| `matches_filter` | The event satisfies every event-matching predicate of the subscription filter `S` actually sent on that step. |

`matches_filter` is read against the filter that was sent, not against what
`S` hoped to find. The predicates are the fields that select events, such as
`ids`, `authors`, `kinds`, tag filters, `since`, and `until`. `limit` selects
no event by itself and is not one of them.

The relay-list step is the worked example. In step 1 of `relay-list-at-seed`
`S` sends `{"authors": ["P1"], "kinds": [10002]}` to B. Before `S` follows any
relay hint in the answer, the returned event must have a valid id and
signature, its author must be P1, and its kind must be 10002. A validly
signed relay list by another key, or an event by P1 of another kind, fails
`matches_filter` even though its id and signature are good.

An event that fails any of the three checks is never used as an observation
and never used for discovery: it cannot count towards `found`, and no relay
it names may be contacted. These fixtures assign no outcome to that
situation. A dedicated mismatched-event scenario will define one.

The target records R1 and R2 are kind 1 text notes. Step 2 of
`relay-list-at-seed` still asks by `authors` alone, so A may return other
events by P1, and the expectation is `events_include`.

Three rules keep the verdicts honest:

1. **A setup fact never substitutes for an observation by `S`.** The verdict
   is read only from what reached `S`.
2. **A timeout is not evidence of absence.** A negative observation requires
   the relay to end the stored results with EOSE. If a queried relay does not
   answer before the driver's timeout, the case is inconclusive, as listed in
   `inconclusive_if`; it is neither passed nor failed.
3. **Knowledge must not leak from setup to start.** If `S` contacts a relay
   that is not in its `start` and was not learned from a retrieved record,
   the run is void (`void_if`). That is a fault in the test, not in the
   system under test.

## Outcomes

| Outcome | Meaning |
|---|---|
| `found` | `S` retrieved the record and it passed `event_id`, `signature`, and `matches_filter`. |
| `not-at-this-source` | A relay answered with EOSE and no matching record. This says nothing about any other relay. |
| `no-path-from-this-start` | Nothing in `start`, and nothing `S` retrieved, led to a relay holding the record. This is scoped to the stated start. |

`must_not_report` lists conclusions a client or report must not draw from the
case. Turning "not at this source" or "no path from this start" into "does
not exist" or "was removed" is an overclaim.

## Executable cases

| Issue #26 case | Fixture | Case ID | Expected outcome |
|---|---|---|---|
| 1.1 | [Known relays](01-known-relays.json) | `known-relays-by-id` | `found` at A and B; `not-at-this-source` at C |
| 2.1 | [Relay-list path](02-relay-list-path.json) | `relay-list-at-seed` | `found` through the relay list |
| 2.2 | [Relay-list path](02-relay-list-path.json) | `relay-list-not-at-seed` | `no-path-from-this-start` |

Cases 2.1 and 2.2 are a pair with one difference: whether the seed relay B
holds P1's relay list `L1`. The seed is the same relay in both and is not A.
If the seed held R2 itself, a plain `authors` query would find it and the
relay list would never be exercised, so both cases verify that R2 is outside
B's record set. In both cases `L1` is also held at A, so the seed is the only
thing that changes.

In step 2 of `relay-list-at-seed`, `S` asks the write relays named by the
list it retrieved. Under NIP-65 an `r` tag with no marker names a relay for
both reading and writing; the driver may encode A either way.

## Deferred requirements

The following pair is required but has no executable scenario yet, following
the precedent of audit finding 15. It is **untested, not passing**, and must
stay listed until runtime support exists to execute it. The two belong
together: the second proves the first is testing something.

| ID | Issue #26 case | Start | Intended outcome |
|---|---|---|---|
| `private-existence-indistinguishable` | 1.6 | The ids of R6 (private, held by C, readable only by V after authentication) and R7 (validly signed, never sent to any relay); relay C; no authentication | Both absent, and nothing `S` can observe differs between them: message types, machine-readable prefixes and text, order, and dependence on the id. This holds for every query interface the relay advertises. |
| `private-record-readable-when-authorized` | 1.7 | The id of R6; relay C; `S` holds V | `found` after authentication, which establishes that R6 is really held. |
