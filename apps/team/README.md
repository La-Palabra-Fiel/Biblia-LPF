# Team Desk

Team Desk is the local, named-human review application for La Palabra Fiel.
It prepares source-bound verse candidates, presents deterministic review gates,
records explicit human decisions, and promotes approved chapter alignment. It
does not mark a book `done` and does not publish to `cgv-data`.

## Start the app

From the repository root:

```sh
python3 apps/team/server.py
```

Then open <http://127.0.0.1:1435/>.

Stop the server with `Ctrl-C`. On startup, Team Desk secures its private local
storage, recovers interrupted preparation records, and warms the book totals
and NT syntax board in the background.

## Configuration

Team Desk loads environment variables, without overriding existing shell
exports, from the first applicable values in:

1. `~/.config/lbf/pipeline.env`
2. the repository-root `.env`
3. `apps/pipeline/.env`

The paid preparation path requires:

```dotenv
OPENAI_API_KEY=...
```

Operator controls:

| Variable | Default | Purpose |
| --- | ---: | --- |
| `LBF_TEAM_HOST` | `127.0.0.1` | Listening host |
| `LBF_TEAM_PORT` | `1435` | Listening port |
| `LBF_TEAM_WORKERS` | `4` | Maximum concurrent paid chapter workers |
| `LBF_TEAM_DAILY_BUDGET_USD` | `50.00` | Daily OpenAI ceiling, including active reservations; `0` disables it |
| `LBF_TEAM_TIMEZONE` | `America/Toronto` | Calendar day used by the daily ceiling |

The Team Desk model and reasoning level are workflow policy, not operator
settings. The current app uses GPT-6.1 Sol at low reasoning. Every paid action
shows a fresh maximum-cost estimate and requires explicit confirmation. The
OpenAI project budget remains the final account-wide limit.

Never commit API keys. The local environment files and `apps/team/var/` are
gitignored.

## Review workflow

1. Sign in with a registered reviewer name and credential.
2. Choose a Protestant-canon book and chapter.
3. Claim the chapter. Only its named holder can prepare or approve it.
4. Review and confirm the displayed preparation ceiling.
5. Prepare the full chapter or one selected verse.
6. Resolve HOLD verses and review the Spanish and source-token alignment.
7. Approve eligible clean verses together or adjudicate a verse individually.
8. Finish the chapter only after every required human confirmation is present.
9. Release the chapter when work is complete.

Preparation rebuilds derived source packets from the pinned sources before a
paid request. Existing compatible candidates are reused. Structural HOLD
packets never reach the paid model. Stopping a running chapter takes effect
after the current verse.

Human approval may write the selected canonical Spanish and promote confirmed
alignment. It never infers `done`, bypasses the repository data contract, or
publishes a book.

## Reviewer credentials

List registered reviewers and their credential-storage state:

```sh
python3 apps/team/manage_users.py list
```

Add a reviewer or rotate an existing credential:

```sh
python3 apps/team/manage_users.py add "Reviewer Name"
```

Convert legacy plaintext credentials to hashed storage:

```sh
python3 apps/team/manage_users.py migrate
```

New credentials must contain at least 12 characters. Only salted hashes are
stored in `apps/team/var/people.json`.

## Private peer-review links

Create or display a book-specific review link:

```sh
python3 apps/team/manage_review_links.py romanos "Reviewer Name"
```

Replace an existing link deliberately:

```sh
python3 apps/team/manage_review_links.py romanos "Reviewer Name" --renew
```

The peer-review page is <http://127.0.0.1:1435/revision-libros>.

## Tests

Run the Python suite from the repository root:

```sh
PYTHONPATH=apps/team:tools python3 -m unittest discover -s apps/team -p 'test_*.py'
```

Run the browser-logic tests:

```sh
node --test apps/team/test_bulk_approval_ui.js apps/team/test_review_queue.js
```

The broader translation procedure and source rules are documented in
[`WORKFLOW.md`](../../WORKFLOW.md), [`DATA_CONTRACT.md`](../../DATA_CONTRACT.md),
and [`tools/pipeline/README.md`](../../tools/pipeline/README.md).
