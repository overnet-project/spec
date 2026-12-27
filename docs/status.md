# Overnet Specification Status

## Current State

The [specifications](../README.md#spec-document-map) are working drafts.
The [three pillars](decisions.md#spec-three-pillars) set the direction.
The table describes what the drafts cover. See the dated notes below for
implementation evidence.

| Pillar | What the drafts define | What remains open |
|---|---|---|
| User control and workspaces | [Identity and approvals](auth.md), [browser sign-in](user-agent.md), [provenance](core.md#spec-adapter-provenance-verification), [selected Tor connections](transport.md), [one-to-one private messaging](private-messaging.md) | Moving personal state between tools, isolated contexts, protected browsing from startup, offline collections |
| Community governance | [IRC](adapters/irc.md#spec-authority-and-moderation) membership and roles, [naming](naming.md#spec-community-continuity) with a trusted registrar and planned transfers | Portable rules and decision evidence, succession, rediscovery and recovery independent of the old provider, switching software while preserving those rules |
| Open, contributed infrastructure | [Relay](relay.md) policy and capabilities, [runtime](programs/runtime.md) permissions and optional [live handoff](programs/live-handoff.md) on one host | Interchangeable offers of capacity, archive and backup guarantees, safe placement of workloads across operators |

The optional [IRC admission capability](relay.md#spec-irc-admission-endpoint)
defines how one relay can serve ordinary traffic and host several resources
while keeping copies out of governance. It is a draft implementation target.
Existing static endpoints, stores and naming callbacks do not establish
conformance. The [semantic fixtures](../fixtures/relay/admission/README.md)
require downstream execution.

## Near-Term Direction

Check existing software, deployments and fixtures against the current rules
before adding features. Report results by profile. For example, IRC
observation, authoritative channels, server presentation, nickname ownership,
private messaging and naming each have distinct requirements.

Useful cases already in this repository include [caller isolation](../fixtures/audit/03-native-caller.json),
[adapter attribution](../fixtures/provenance/), [planned transfers](../fixtures/naming/transfer.json),
[conflicting histories](../fixtures/naming/resolution.json),
[volunteer relay limits](../fixtures/relay/valid-relay-info-volunteer-basic.json)
and [refusing another instance’s secret handle](../fixtures/runtime-secrets/invalid-secret-handle-wrong-instance.json).

<a name="spec-pillar-checks"></a>

## How to check the goals

Use the [repair club example](faq.md#spec-repair-club) to review proposals.
These design checks include cases the drafts cannot yet express. They add
no requirements to current profiles.

| Try this | Check the result |
|---|---|
| Open the public guide in a fresh client that supports protected reading. Drop the route during discovery and again during retry. | Protection starts by default before the first lookup. No sign-in, direct service connection or local lookup of the service name. Opening the downloaded copy offline makes no network request. |
| While signed in to the club, open its guide in a separate context without choosing an identity. | The service gets no user key, sign-in cookie or other account credential. Signing in deliberately makes the account recognizable even on a protected route. |
| Sign in to the club separately from email. Import a note, a bookmark, an adapted post and a queued reply into a tool on a different origin. | The note stays personal. The bookmark grants no access. Re-export preserves the original attribution and the adapter’s evidence. No credentials or approvals transfer. Nothing is posted. |
| Try sending a private reply through a mail gateway that can read it. | The app explains who could read the message and stops until the user chooses that less private delivery method. |
| Propose a hosting move under founder control and under a rule requiring a council majority. | Accept an authorized founder in the first case. Reject a lone officer in the second. Neither can count newly proposed voters or amend the rules without authority. |
| Move the forum with council approval. Try to amend the charter using only that approval on the replacement service. | The service and an independent client still require the separate member vote. Reject a destination that can display the charter but cannot enforce that rule. |
| Reconnect after the old host disappears. Repeat with and without a trusted checkpoint. | Verify the same community and fresh route independently of the old host. Without a checkpoint, explain what history can no longer be checked. Pause writes on stale or conflicting proof. |
| Move a named channel to a new authority, even one using the same URL. | With naming v1 the hosts never both have valid write authority for that object. Preserve evidence for old actions and require fresh grants for new delegated writes. |
| Transfer a members-only room. Try an expired invite, a removed member and a host that would expose the room. | Preserve restrictions on the new service. Do not revive old rights or transfer the room to the unsafe host. |
| Lose the old host before recovery. | Check independent evidence, the last accepted state and the authority to resume. Report what is missing. A reachable replica alone cannot take over. |
| Start a sister club using a guide licensed for reuse. | It has a new identity, no automatic members and no inherited access to private material. |
| Withdraw a capped mirror. Restore an encrypted backup, then try a stale copy, a missing copy and missing keys. | Report actual availability. The mirror gains no governing power or decryption keys. An older backup that decrypts cannot by itself restore current authority. |
| Offer the same machine for a public mirror and a program handling secrets. | Accepting the mirror alone leaves the program unauthorized. Check workload limits and which operators would see plaintext before running it. |

For each interoperability claim, compare the same successes and failures in
at least two independent implementations at that boundary. Record the profile,
trust assumptions, evidence and observed results. Structural fixture checks,
signature verification and agreement on permissions answer different questions.

## Milestones and Historical Notes

<a name="spec-audit-corrections"></a>
<a name="specification-audit-corrections-2026-09-15"></a>

### Specification Audit Corrections (2026-09-15)

The spec-only audit corrections tighten removal scope, live grant expiry,
native caller identity, authoritative replay ordering, safe IRC serialization,
and JSON/reference validation. Presence snapshots now use regular kind `7800`
events; topics retain kind `37800`. Object reads require an explicit author.
Authority records use a distinct `urn:overnet:adapter-authority:` identifier,
and IRC channel/DM identifiers use RFC1459-folded names. Dynamic group IDs now
have an exact shared construction. Browser v1 explicitly requires
pre-provisioned names when using the naming profile.

These are draft interoperability changes, not an implementation-status claim.
The [audit regression scenarios](../fixtures/audit/README.md) track each finding.
Implementers must coordinate deployment of the changed kinds, IDs, and
object-read request shape; old signed events MUST NOT be edited or silently
reinterpreted under new identifiers. Any migration must retain verified legacy
history in an explicit legacy context and publish newly signed records where
needed. Deployments MUST NOT silently merge distinct old objects merely because
their labels now fold alike. Legacy presence snapshots cannot recover a topic
already discarded by replaceable storage; a fresh topic observation is needed.

The dated implementation notes below are historical observations. This audit
did not re-verify implementation conformance.

### Browser Client and Embedded Agent (2026-09-11)

The [Authentication Specification](auth.md) now permits an agent hosted inside
a trusted browser extension as well as a separate local process. Native socket
transport is a binding, not a requirement for every agent. The shared rules now
also cover identity creation/import, encrypted agent-managed storage, unlocking,
backup/restore, and durable identity and trust state across restarts.

The [User Agent draft](user-agent.md) defines browser binding version 1:
`provider.info`, `authenticate`, and `cancel`. It preserves the existing shared
challenge and signed result objects, and the initial browser integration's
string error field, while adding machine-readable error codes. It defines caller
isolation, trusted interaction, cancellation, timeouts, and restart behavior.
Local session handles and administrative operations remain private to the agent.

The local `overnet-client` implementation now hosts a TypeScript agent in the
Firefox extension. It implements encrypted identity storage and backup/restore,
local locking, remembered approvals, and the public browser binding. An isolated
Firefox check completed authentication and IRC registration against debserver
using the existing Kiwi plugin, without native messaging. A separate SDK sign-in
example verified responses at its service and exercised independent origins,
denial, remembered access, and browser restart with a locked identity.

This is the first browser implementation, not full native-agent IPC or Overnet
core conformance. Service trust remains provisional; existing pins that cannot
be satisfied are rejected. Signed Firefox distribution and other browser targets
remain release work. The previous Perl agent and connector remain available for
native clients and migration. Repository organization, TypeScript, and the
choice of Nostr library are implementation decisions, not protocol rules.

### Persistent IRC Nickname Ownership (2026-09-11)

The [IRC specification](adapters/irc.md#spec-optional-persistent-nickname-ownership)
now defines optional persistent nickname ownership within one configured IRC
network. `NickServ REGISTER` and `DROP` use the connection's authenticated
identity key, with no nickname password. Claims survive disconnects and restarts;
SASL completes before a pending claimed nickname is admitted. The rules also
cover case folding, atomic claims, owner-only release, and identity changes.

This is an implementation target, not a feature of the currently deployed IRC
server. It does not extend the naming specification's hosted-channel binding
or give nicknames global identity semantics.

### Shared Authentication (2026-09-10)

The [Authentication Specification](auth.md#spec-shared-service-challenge-and-response)
now owns the shared challenge/response, optional session grants, and grant
verification rules extracted from IRC. The local auth-agent API remains in the
same document. IRC defines its commands, SASL framing, scope values, and
application authorization while reusing the shared exchange. Event kinds, tags,
and payload fields are preserved; other application bindings can reuse them.

### User Agent Draft (2026-09-10)

The initial draft proposed a browser binding to the existing authentication
agent. The 2026-09-11 update above defines the first public binding and permits an
embedded agent. Authentication, approval, delegation, and session semantics
remain defined in [auth.md](auth.md).

### Naming and Hosting Authority Draft (2026-09-05)

The [Naming and Hosting Authority Specification](naming.md) now defines an
optional first version of shared namespace registration and routing authority:

- unique canonical names within an explicitly trusted namespace;
- one active registrar per namespace, with durable atomic registration;
- immutable target identity and signed, controller-authorized binding history;
- fresh signed lookup proofs, explicit absence, and conflict/rollback handling;
- one active host per object and planned suspension/transfer rules;
- optional runtime service methods and the `irc.naming.nip29.v1` binding;
- body schemas and semantic conformance fixtures.

The core reference library now includes signed naming-record and complete-history
verification, the IRC binding's recorded constraints, fresh-proof checks, and a
verification wrapper with single-use nonces and required persistence callbacks.
Its tests execute the normalization and resolution scenarios with real signed
events, including rollback and conflict retention across restart. This is not
full naming-profile conformance: network resolution, durable backend integration,
registrar transactions, and relay/IRC adoption remain follow-up work. Current
static IRC deployments retain their existing profile and do not acquire shared
namespace guarantees automatically.

The [initial home namespace operating policy](operations/home-namespace.md)
records ownership, admission, hosting approval, dispute handling, and recovery
responsibilities for the first LAN deployment. It does not enable naming support
or change the protocol's authorization rules.

Automatic failover, registrar key rotation, multi-writer operation, and complete
message distribution and storage remain outside this naming version.

Earlier checkpoints recorded working Perl core validation and IRC observation
mapping alongside the first runtime and authentication drafts. These were
partial implementation milestones, not conformance claims for later profiles.

## What Is Not Stable Yet

The following areas should still be treated as open design territory:

- broader application profiles, including chat, email, code hosting, marketplaces, and websites
- additional adapters, including email and GitLab
- storage/replication profiles
- richer authority and moderation models
- deployment validation of the specified presence and authoritative recovery rules
- mature and implementation-tested service-level semantics for Overnet program APIs
- mature and implementation-tested auth-agent semantics, service identity discovery, and cross-program session UX
- relay/query capability details beyond the current baseline
- user-scoped IRC mode mapping
- cross-implementation conformance of the specified IRC privilege and membership rules
- IRC write-back and synchronization behavior

## Interpretation Guidance

When the core and a companion adapter spec interact, use this priority:

1. the Overnet core remains authoritative for shared protocol rules
2. the adapter specification is authoritative for source-system-specific mapping rules
3. fixtures record the expected results for specific cases under those rules.
   Structural validation alone establishes neither security nor interoperability

If an implementation and a companion specification disagree, the implementation should be corrected rather than silently becoming the de facto specification.
