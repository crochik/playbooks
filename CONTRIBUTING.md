# Contributing

Anyone can add a book, a playbook or a lesson, or improve one that is here.
Everything is plain markdown, so you need no code, only AI Switchboard on a
computer (Mac, Windows or Linux) to try what you write.

New to writing them? The book [Write your own playbooks](books/write-playbooks/INDEX.md)
is a hands-on guide to both, with worked examples you can run, and the
playbook editor has an AI chat that drafts and revises them with you.

## How it works

1. Fork this repository and clone your fork.
2. Write or change a book, a playbook or a lesson, and try it in Switchboard
   (below).
3. Open a pull request against `main`. A quick check looks at file names,
   sizes, links and each book's shape, and its log names any problem. Fix
   those and push again.
4. A maintainer then runs the app's full checks (that every step was read,
   every lesson parses and every link points at a file in the book), and
   tells you on the pull request if anything needs changing. Once it is
   merged, they regenerate `index.json`. Don't edit it by hand. New and
   changed items reach the app when `main` is published to the `stable`
   branch.

## A book

Everything is in a book: a folder, `books/<book-id>/`, with a `COVER.md`,
an optional `INDEX.md`, and the playbooks, lessons and files it holds.
[FORMAT.md](FORMAT.md) describes it. Add to a book that fits, or start a new
one with its own cover. Put your name in the cover's `author:`; it is shown
with the book.

Links in any of its markdown open the book's playbooks, lessons and files,
or a web page. Pictures come only from the book's own files.

## A playbook

A playbook is `books/<book>/playbooks/<name>.md`, and the `<name>.lock` the
app writes beside it. Look at the ones here for the format; the app's
editor also explains each step as you write.

1. In Switchboard, open **Playbooks**, choose **Open folder** and pick the
   `books/` folder of your clone. Each book shows with its cover.
2. Open a book and write a new playbook in its `playbooks/` folder, or open
   one to change it.
3. Press **Prepare**. A model reads each step once and the app saves how it
   read them in `<name>.lock`. Use a strong model for this: every later run
   follows the lock, even on a small model.
4. Run it a few times, then commit both the `.md` and the `.lock`.

Rules the checks apply:

- File names are lower case letters, digits, dots and dashes.
- Every step must be read in the lock, unless the playbook says what tools it
  needs with `Needs:` (Mail, say). Those steps are read on each device,
  against the tools it has there.
- No errors from the app's checks. Warnings are shown but don't fail.

## Lessons

A book with lessons is a lesson pack: a `README.md` that lists its lessons,
the lessons under `lessons/`, and any `files/` they work on.

1. In Switchboard, open **Learn**, then **Lesson store**, choose **Open a
   folder…** and pick your book's folder.
2. The app reads the folder again each time you come back to Learn or press
   refresh, so you can edit a lesson and see the change straight away. Errors
   name the file and line.

Rules the checks apply:

- The folder is named after the pack's `id` (in the `README.md`).
- Every lesson has `path:` and `unit:` in its front matter and no errors.
- Lessons say what model they need, and work on a free local model unless
  they say otherwise (`runs_on`). Say plainly what stays on the device and
  what goes to a cloud service.

To add lessons to a pack that is already here, add them to its `README.md`
and its `lessons/` folder, in the same pull request.

## Every file

- Names are letters, digits, dots and dashes.
- A file is at most 1 MB, and a lesson's text at most 256 KB.
- Every link to the book's own files points at a file that is there.

## Licence

By contributing you agree that your work is published under
[Creative Commons Attribution 4.0](LICENSE), like everything here. Only
contribute what you wrote or have the right to share that way.
