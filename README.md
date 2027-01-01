# vdo-creator-action-workflow

Runs the weekly documentary pipeline from the private
[`SathiyarajS/video-creator`](https://github.com/SathiyarajS/video-creator) repository.
This repository holds only the workflow and its settings; the pipeline code stays
in `video-creator`.

**YT upload automation**, the part that uploads finished films to the owner's YouTube channel,
uses YouTube API Services: [Privacy policy](PRIVACY.md) · [Terms of use](TERMS.md) ·
[YouTube Terms of Service](https://www.youtube.com/t/terms) ·
[Google Privacy Policy](https://policies.google.com/privacy)

## What a run does

1. Checks out `video-creator` (`main` by default) with a read-only deploy key.
2. Runs compilation and the offline story/visual/Grip regression gate before paid work.
   A **tests only** run executes the full test suite.
3. Runs the pipeline: script, narration, images, render, Short.
4. Uploads the YouTube-ready files to Azure Blob storage and sends the links by
   Telegram and email.

Nothing the run produces is stored on GitHub: no artifacts, no file listings in the
run summary.

## Triggers

- **Schedule:** Saturday 09:00 IST (03:30 UTC).
- **Manual:** Actions → *Weekly video* → *Run workflow*. Inputs: build the Short,
  an optional subject name, which `video-creator` branch, tag or commit to run, and
  **tests only** (check out, install and test, with no paid calls).

**Keeping the schedule alive:** GitHub disables scheduled workflows in a public repository
after 60 days without activity. On Saturdays a small `keepalive` job makes one empty commit
whenever this repository has been quiet for 45 days.

## Settings

**Secrets** (credentials and personal details):
`VIDEO_CREATOR_DEPLOY_KEY`, `OPENAI_API_KEY`, `POLLINATIONS_API_KEY`, `AZURE_TTS_KEY`,
`AZURE_STORAGE_ACCOUNT_NAME`, `AZURE_STORAGE_ACCOUNT_KEY`, `AZURE_STORAGE_CONTAINER_NAME`,
`AZURE_TABLE_CONNECTION_STRING`, `CONTACT_EMAIL`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`,
`SMTP_USER`, `SMTP_APP_PASSWORD`, `EMAIL_TO`, `SERPAPI_KEY` (book search for the description).

**Variables** (settings that are not secret; an unset one uses the code default):
model choices (`SCRIPT_MODEL`, `UTILITY_MODEL`, `LEDGER_MODEL`, `ARC_MODEL`,
`NARRATION_MODEL`, `EDITORIAL_MODEL`), image settings (`IMAGE_PROVIDER`,
`OPENAI_IMAGE_MODEL`, `OPENAI_IMAGE_QUALITY`, `IMAGE_FALLBACK_MODELS`,
`THUMBNAIL_FALLBACK_MODELS`, `POLLINATIONS_MODEL`, `POLLINATIONS_REFERENCE_MODEL`,
`IMAGE_WORKERS`), `AMAZON_AFFILIATE_TAG` (your Associates tag for book links), voice (`AZURE_TTS_REGION`, `AZURE_TTS_VOICE`) and
`AZURE_STORAGE_ALLOW_PUBLIC`, and the voice: `VOICE_BASS` (low-end weight, default 1.0)
and `VOICE_GRAVEL` (rasp, default 0); the defaults give the plain voice chain.

## Rotating the deploy key

Delete the `vdo-creator-action-workflow (read-only)` deploy key on `video-creator`,
add a new read-only key there, and store its private half as `VIDEO_CREATOR_DEPLOY_KEY`
here.

## Grip and package-only runs

Grip is the sole Short path; `build_teaser_short` remains the compatible checkbox.
`shorts_only` builds from a saved film kit when available. Use `package_only=metadata`
or `thumbnail` with `person_override` to revise only that saved film package; this
requires an existing kit and cannot be combined with `shorts_only` or `script_only`.
These modes update Azure review files, not the published YouTube upload.

`IMAGE_LIMIT` (150 when unset) caps image request attempts shared across roles,
providers and retries. Animations are part of the effects library like every other
effect: chosen per film (the animation plan, and again at the final cut), checked
against real data, with any limits in code. `ANIMATIONS=off` is kept only as an
emergency switch.
No model upgrades are imposed by these changes. The private code repository also
runs its full offline suite on pushes and pull requests without generation secrets.

### Compare narration without generating media

For a small cross-field comparison, update `comparisons/suite.json` with pinned
baseline/candidate code commits and one to four `cases` (`id`, `name`, `about`).
**Compare narration across fields** runs at most two cases concurrently, with one
sample per revision. It shares each baseline's source, evidence ledger and target
word budget with its candidate. Optional per-case `baseline_run_id`,
`baseline_artifact` and `baseline_file` (`before.json` or `after.json`) reuse an
existing sample after verifying its subject, code revision and evidence hashes.
Each case produces a separate `narration-comparison-<id>` artifact and run summary.
With root `candidate_mode: "review"`, every case must reference a saved run; the
candidate reuses that artifact's `after.json` and runs only its final review.
Reports preserve the original generation commit/usage and label the extra review.
Only a suite-request change or manual dispatch starts it; there is no schedule,
media generation, publishing, state-table write or notification. Passing tests and
editorial improvements are not evidence of measured audience engagement.

**Compare narration** runs one before/after text sample. Update
`comparisons/request.json` with the subject, a short identity description and full
`baseline` / `candidate` commit SHAs from `video-creator`, then commit the request.
Only a change to that request on `main` triggers the comparison; editing ordinary
workflow or pipeline files does not. It can also be run manually with the current
request. Each request incurs two text generations and one shared research pass.

Both samples use the same frozen source, evidence ledger, model variables and word
budget, while generating independent outlines. The run summary and the
`narration-comparison` artifact include full scripts, titles, thumbnail text,
remaining review notes and per-stage token usage. Artifacts are retained for 14 days.
Estimates use the pipeline's rate table; the baseline includes research costs that
the candidate reuses. No images, TTS, video rendering, uploads, subject-state writes
or Telegram/email notifications run. This comparison evaluates writing; viewer
engagement still needs to be measured after publication.

For a follow-up candidate, add `baseline_run_id` to the request to reuse a completed
comparison's `before.json`. The action checks its subject, baseline commit and
source/evidence hashes before generating only the new candidate. The earlier run's
artifact must still be available. This keeps the baseline fixed and avoids paying
for its research and narration again.

Set `candidate_mode` to `review` together with `baseline_run_id` to reuse that run's
candidate narration as well and rerun only the final editorial review. The report
labels this mode, records the original generation commit and separates the extra
review cost. Omit the field (or use `generate`) for a fresh candidate screenplay.


For a fresh comparison on already frozen evidence, set `candidate_mode` to
`generate` and add `fresh_baseline: true` to each case with a `baseline_run_id`.
The selected artifact provides only source, fact ledger and word budget. Both
pinned revisions generate new outlines, narration and packaging and receive exactly
one normal final review. The runner verifies the evidence hashes and review-call
count. This avoids comparing a freshly generated candidate with a baseline that
received extra review passes. It does not remove stochastic variation or measure
viewer engagement. No images, voice, publishing or notifications are produced.

## Publishing to YouTube

Nothing runs on its own. You start each upload.

1. **Upload (API, from Azure):** Actions › **YouTube upload** › Run workflow. Paste the
   "... is ready for YouTube" email as it is into the first box. In **Publish at**, choose
   when they go public, in India time: `2027-01-05 18:30` (or `6:30 PM`), `18:30` for
   today, or `none` to keep them private. A time that has passed stops the run before
   anything is uploaded. Left blank, both videos go up
   **private, scheduled for 8:00 PM IST the same day**, with titles, descriptions, tags,
   translations, thumbnails, category, playlist, AI use (Yes) and paid promotion (No). If
   you start it less than 15 minutes before 8 PM, or after 8 PM, the videos stay private
   with no schedule. It never moves the release to another day. The repository variable
   `YOUTUBE_RELEASE_TIME` (HH:MM, India time) changes the time, and `off` never schedules.
   Needs the secrets `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET` and
   `YOUTUBE_REFRESH_TOKEN`, made with `scripts/youtube_auth.py` in the pipeline code. Tick
   **test_only** once to check the sign-in.
2. **In YouTube Studio, from Claude Code:** the skill
   `.claude/skills/youtube-studio-finish/SKILL.md`, given the same email, adds the translated
   thumbnails, the 10-second end screen and the Short's related video. After the release it
   posts and pins the comment. To post the comment from GitHub instead, run the workflow
   again with **comments_only** ticked after the release, then pin it in Studio.
