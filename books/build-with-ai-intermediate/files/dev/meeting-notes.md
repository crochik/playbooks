# Pantry app: weekly team notes

Notes from the Pantry team's Monday meetings, newest last. Pantry is a
shopping-list and recipe app for iPhone, Android and the web. Attendees are
usually Priya (mobile lead), Tomás (backend), Jun (design), Ada (product) and
Wen (support).

## January 6

Ada opened with the plan for the quarter: fewer crashes, a faster first
launch, and the most requested feature from the support inbox, which is
using the app in a shop with no signal. Wen confirmed that "the list is
empty in the shop" is still the top complaint, about one ticket in five.

Priya reported the crash rate at 0.8% of sessions on Android, mostly from the
image cache on older phones with little memory. She will cap the cache at
50 MB and drop full-size photos after a week. iPhone is at 0.2%.

Tomás said the sync service handled the holiday peak without incident. The
database is at 60% of its disk, so he will archive lists untouched for two
years. Nobody objected.

Jun showed three sketches for the new recipe card. The team liked the one
with the large photo, but it pushes the ingredients below the fold on small
phones. Jun will try a version with the photo as a banner.

Actions: Priya caps the image cache. Tomás archives old lists. Jun redoes the
recipe card for small phones.

## January 13

Priya's cache cap went out in 2.1.4. Android crashes fell to 0.5% in the
first three days. The remaining crashes are in the barcode scanner on two
Samsung models; she has asked the camera library's maintainers.

Ada shared research on the offline problem. Eleven of the twelve people
interviewed open their list in the shop, and seven said it had been blank or
stale at least once. Most of them don't know the app needs a connection at
all. Two had switched to paper.

Tomás explained why it happens: the list screen always asks the server for
the latest version, and shows nothing until it answers. A cached copy
exists, but the app doesn't use it when the request is slow, only when it
fails outright, which in a basement shop can take thirty seconds.

Jun presented the banner version of the recipe card. Approved for the next
release.

Actions: Tomás writes up options for offline lists. Priya follows up with the
camera library.

## January 20

Short meeting, Ada was out.

Tomás walked through three options for offline lists:

1. Show the cached list immediately and refresh in the background. Cheap,
   but edits made offline would still fail.
2. Full offline editing with a queue of changes sent when the phone is back
   online. Needs a rule for conflicts, when two people edit the same list.
3. A read-only "shop mode" that downloads the list before you leave home.
   Simple, but people forget to switch it on.

Priya prefers option 2 because shared lists are the point of the app; a
household edits the same list from two phones all the time. Tomás worries
about conflicts. Jun asked whether we could show both versions and let
people pick. Everyone agreed that would be confusing in a shop.

No decision; Ada to weigh in next week.

Wen mentioned a cluster of tickets about the web app logging people out
every day. Tomás thinks the session cookie lifetime was shortened by
mistake in December.

Actions: Tomás checks the cookie lifetime. Everyone reads the options doc.

## January 27

Tomás confirmed the cookie bug: a config change set sessions to 24 hours
instead of 30 days. Fixed on Tuesday; tickets stopped by Thursday.

Ada joined the offline discussion. Her view: people lose trust in the app
the first time the list is blank, so showing the cached copy at once
(option 1) should ship regardless, and quickly. Full offline editing is the
real fix, but she wants to understand conflicts better before committing.

Priya ran a small test with her own household's list over a week: 41 edits,
and only one time did two phones change the same item within a minute of
each other. Tomás said that matches the server logs, where under 1% of edits
touch an item someone else changed since the editor last synced.

Jun raised accessibility: the "syncing" spinner is the only sign of being
offline, and it isn't announced by screen readers. Agreed to add a clear
"Offline, showing your saved list" banner.

Actions: Priya ships option 1 (cached list first) in 2.2. Jun designs the
offline banner. Tomás drafts conflict rules for option 2.

## February 3

2.2 is in review with the cached list shown first. Early testers say the
list now appears instantly in the shop. One tester was confused that an
item they had ticked off at home was unticked again in the shop; that tick
was made offline and never reached the server, which is exactly what option
2 would fix.

The barcode scanner crash turns out to be a known bug in the camera library,
fixed in its next version. Priya will upgrade once it is out.

Jun showed the offline banner: grey, at the top of the list, with the time
of the last sync. Wen asked for the banner to link to a help page explaining
what works offline. Agreed.

Tomás presented conflict rules for discussion:

- Ticking and unticking: whoever acted last wins.
- Renaming an item: last edit wins, and the other version is kept in the
  item's history for a day.
- Deleting an item someone else edited: the edit wins, and the item comes
  back.

Priya thought the delete rule would annoy people. Ada asked for numbers
before deciding.

Actions: Tomás pulls a month of edit logs to count each conflict type. Wen
writes the offline help page.

## February 10

Ada was at a conference; Priya chaired.

Tomás's numbers from January: 2.3 million edits, of which 0.6% would have
conflicted under full offline editing. Of those, 81% were ticks, 15% were
quantity or name changes, and 4% involved a delete. A delete followed by an
edit from another phone happened 212 times in the whole month.

Jun asked how people would know a conflict happened. Tomás suggested a small
note on the item ("Sam changed this on their phone"), shown once.

The team discussed whether to build the queue on the existing sync protocol
or move to a newer library that supports offline changes out of the box.
Tomás estimated six weeks either way, but the library would also give us
real-time updates between phones later. He prefers the library.

Wen reported that the offline help page is live and has been viewed 900
times in a week.

Actions: Tomás prototypes the queue on the new library. Priya and Jun test
the conflict note on paper with five users.

## February 17

**Decision on offline editing.** Ada approved full offline editing (option 2)
for release 2.3, built on the new sync library, with Priya as the owner and
Tomás on the server side. The conflict rule is "last edit wins" for every
kind of change, deletes included, with the other version kept in the item's
history for seven days and a one-time note on the item. Tomás's
"edit beats delete" rule was dropped: in the paper tests four of five people
expected a delete to stick. Target date is March 31. If the library isn't
ready by March 10, the team ships option 1 alone and moves offline editing
to 2.4.

Priya will split the work into three parts: the change queue on the phone,
the merge on the server, and the conflict note in the UI.

Jun asked for the conflict note to use the person's name from the shared
list, not their email. Agreed.

Wen asked how support should answer "my change disappeared". Tomás will add
a support tool that shows an item's history.

Actions: Priya writes the 2.3 plan. Tomás sets up the new library in
staging. Jun finishes the conflict note design.

## February 24

The 2.3 plan is written and shared. Priya estimates the phone side at four
weeks and is worried about the web app, which has no local database today.
The team agreed the web app gets read-only offline (cached lists) in 2.3 and
full editing later.

Tomás has the new library running in staging. Sync between two test phones
takes under a second when both are online. One problem: the library's
client adds 1.8 MB to the Android app. Priya said that is acceptable.

The camera library released its fix; the barcode crash is gone in the 2.2.2
beta.

Ada asked for a privacy check, since the change queue stores list edits on
the phone until they sync. Tomás confirmed they are stored in the app's
private storage, and are removed after syncing.

Actions: Priya starts the phone queue. Tomás writes the server merge. Ada
books the privacy review.

## March 3

Progress check on 2.3. The phone queue works on Android and iPhone in
internal builds. The server merge passes Tomás's tests, including a test
that replays a whole January day of real edits in random order.

Jun showed the final conflict note. Wen tested it with two support
colleagues, who understood it straight away.

The privacy review raised one point: the history kept for seven days should
be included in the "download my data" export. Tomás will add it.

Ada confirmed the March 10 check is a formality now; the library is ready.

Actions: Tomás adds history to the export. Priya starts beta testing with
200 households.

## March 10

Go for 2.3 confirmed. Beta households made 48,000 edits in a week, with 310
conflicts, all resolved by the rule without complaints. Two beta testers
asked for an "undo" on the conflict note; noted for 2.4.

The web app's read-only offline lists are done.

Wen asked for the release notes to say clearly that offline editing is on
phones only. Agreed.

Actions: Priya prepares the release. Wen updates the help page. Jun
prepares the app store screenshots.

## March 17

Release 2.3 submitted to both stores, and the web update is scheduled for
Thursday. The team will watch sync errors closely for the first week.

Next quarter's candidates: undo for conflicts, real-time updates between
phones, and meal planning. Ada will bring a proposal on March 24.
