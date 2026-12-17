# Overnet FAQ

## What is Overnet?

Overnet helps independently run apps and services work together. You should be able to switch apps without leaving your community. Your community should be able to switch hosts and keep its members and rules.

The [drafts](status.md) cover parts of this today. The repair club below illustrates what we’re working toward.

<a name="spec-repair-club"></a>

## What would that mean for me?

Imagine you find a repair club’s public guide to fixing a bicycle. You could read it without signing in. An app could use a protected connection from the start and show you what the club can still see. Once you’ve downloaded the guide, you could open it offline without contacting the club.

If you joined the club, you could use a digital key you keep yourself. You might use the same identity elsewhere or keep one just for the club.

You could use your regular chat app. Or you could bring the club’s updates, your email, and your own repair notes together in a **workspace** in your browser. You’d see where each item came from. Putting a note next to a club post wouldn’t send it to the club. To share it, you’d choose what to send, where, and which account to use.

If you switched to another compatible tool, you could take your notes, preferences, and bookmarks. The export wouldn’t give the new tool permission to post. Keeping a bookmark wouldn’t restore access to a room after your membership ended.

## Who runs the club?

Suppose members elect a council to choose the forum software and hosting provider. Changing the club rules takes a separate vote of the members. If the council moved the forum, you could check who approved the move, even if you missed the announcement. The new forum would still have to limit the workshop to members.

Someone else could offer a copy of the public guides. That wouldn’t let them admit members or read private discussions. If a few members wanted to start a sister club, they could reuse guides they have permission to copy. That’s a **fork**. Everyone decides for themselves whether to join the new club.

## What are some examples of Overnet applications?

- Try the [local IRC demo](https://github.com/overnet-project/irc-server#quick-start). An IRC service can recognize your signed-in identity even if you change nicknames.
- The [email project](https://github.com/overnet-project/email-server) is testing how familiar mail software can work with Overnet. Ordinary email still has its own delivery and privacy rules.
- A future code review app could follow a GitHub issue and a GitLab merge request together. You’d need permission on each site to post there.
- A private messaging app could let you reach people by their Overnet identities without exchanging phone numbers.

## How does Overnet work?

Overnet builds on Nostr, which lets people sign messages with their own digital keys and share them through servers called relays. The [Overnet drafts](../README.md#spec-document-map) describe what those messages mean, how people sign in, and who’s allowed to do what.

## Why not just use Nostr? What does Overnet add?

Overnet connects to existing systems through **adapters**. An adapter could report that it saw a message from Alice on an IRC network. Its signature identifies the key that signed the report. Your app can check whether it trusts that key to report on this network. It still has no signature from Alice.

Keeping track of the source and what can be verified is called **provenance**. An app can show messages from several places while keeping those distinctions clear. An outside service still decides what it lets an adapter read or send.

<a name="what-is-a-decentralized-internet-and-how-is-overnet-decentralized-exactly"></a>

## What’s a relay, and who runs the Overnet network?

Overnet is decentralized. Anyone can run a service without asking a central operator for permission. Each service can decide who it will serve. If a service closes, you can still use your key elsewhere.

A relay is a server where apps leave signed messages for other apps to pick up. Some apps require relays that understand extra Overnet rules. A message posted to one relay doesn’t automatically appear on every other relay.

You can use an app without running a server. A community can run its own relay or use one that someone else provides. Volunteers can [run a relay](https://github.com/overnet-project/overnet-perl/blob/main/relay-perl/deploy/podman/README.md#install-and-start-the-service-rootless) without taking on the job of running the app.

## Who can see what I do on Overnet?

An Overnet sign-in shows that you control a key. It doesn’t require an email address or phone number. A service can still ask for other information.

A server can read the conversation in a members-only room if it handles the text in the clear. For [private messages](private-messaging.md#spec-message-privacy), check where the app encrypts and decrypts the text. If that happens only on your device and the recipient’s, the relay can carry the message without reading it.

The [transport draft](transport.md) describes how an app can send selected connections through Tor. That doesn’t cover all your browser traffic. A site can still recognize your account, and using the same public key in two places can link them.

## Who decides what’s allowed on Overnet?

That depends on the service. One person might run the server and the community. Another community might give those jobs to different people. A relay operator can decide what their relay accepts and stores. That alone gives them no say in who can join a room.

There’s no single moderator for all of Overnet. If one service bans you, that ban doesn’t automatically apply to an unrelated service. If the club moves its forum to a new host, the club’s own bans still apply.

The [IRC draft](adapters/irc.md) describes specific ways to check room permissions. The club’s election and a move that works across different forum apps are still [design goals](decisions.md#spec-three-pillars).

## What does Overnet give application developers?

Overnet gives apps a shared way to describe data and check who’s allowed to change it. For example, two apps can agree that an update changes a chat room’s topic rather than adding a chat message. Adapters can translate data from other systems into that same format while keeping track of where it came from.

Overnet also defines a [shared runtime](programs/runtime.md) that handles common jobs like storing data, subscribing to updates, and controlling what a program can access. That lets developers spend more time building what makes their app useful and less time rebuilding the basics.
