---
name: youtube-studio-finish
description: Publish a delivered film to YouTube entirely in YouTube Studio, from the Claude app or Claude Code with the Claude in Chrome browser. Downloads the film's files from storage, uploads the main film and the Short, fills in titles, descriptions, tags, every translated title, description and thumbnail, the AI use answer, a 10-second end screen, the audience, the playlist and the Short's related video, schedules both videos for 8:00 PM IST, and posts and pins the comments once they are public. Use when the user pastes the "... is ready for YouTube" email with ssblobytdata storage links, or asks to upload or finish a film in YouTube Studio.
---

# Publish a film in YouTube Studio

This works from the Claude app (desktop) or Claude Code, as long as the Claude in Chrome tools
(`mcp__claude-in-chrome__*`) are connected. Those tools act in the person's own Chrome, which
is already signed in to the channel. Do everything in **YouTube Studio**
(https://studio.youtube.com) in that Chrome. Never use the YouTube API.

If the Chrome tools are missing or can't reach Chrome, say so and stop. Don't start a separate
browser, because Google won't let it sign in to the channel.

**Where the files are.** There are two cases:
- **Shell on the person's computer** (Claude Code, or a working device bash): download with
  `curl -fL` into `~/YouTube films/SLUG/`, and read the JSON with `python3` or `jq`.
- **Chrome only** (the Claude app with no shell on that computer): the cloud workspace's shell
  is a different machine, and Studio can't take files from it. So open each file's link in
  Chrome so it downloads to the computer's Downloads folder, and attach from there. Read
  `youtube-upload.json` and `youtube-details.txt` by opening them in a Chrome tab.

**Usual case: the API upload has already run.** The person starts the **YouTube upload**
workflow in SathiyarajS/vdo-creator-action-workflow by hand (Actions › YouTube upload, with
the email pasted into its first box). Nothing there runs on its own. The workflow uploads
both videos from Azure as **private**, scheduled for the **Publish at** time chosen when the run
was started, or **8:00 PM IST the same day** if that was left blank. The time is the receipt's
`release_at`, in UTC; show it to the person in IST. With "none" chosen, or a blank run
started too late for 8 PM, the videos stay private with no schedule. In the second case the
receipt says `release_missed: true`. It also sets the titles, descriptions,
tags, translations, main thumbnails, category, audience, playlist, AI use (Yes) and paid
promotion (No), and writes `BASE/youtube-receipt.json`. When that receipt exists:
- Don't download or upload the videos.
- Open `main_id` and `short_id` in Studio and do:
  - the translated thumbnails (step 2)
  - the end screen (step 1a)
  - the Short's related video, and its thumbnail if the receipt lists it as a problem (step 3)
- **Schedule:** leave an existing schedule alone. If there's none, ask the
  person when to release, and never publish at once. Then schedule as in step 4, using the
  time they give.
- Check (step 6) that AI use is Yes and paid promotion is No. Fix only what's wrong.
- **Comments, once the videos are public:** post and pin them as in step 5. If the person
  ran the workflow with **comments_only** after the release, they're already posted, so
  only pin them.

The full Studio upload below is for when there is no receipt. If the person would rather use
the API upload, tell them to run that workflow first.

## 0. Input, files and progress

The input is the "... is ready for YouTube" email, pasted as it is. From its links, take the
folder URL, for example
`https://ssblobytdata.blob.core.windows.net/public-uploads/youtube/2026-12-30-the-salt-march/`.
Call it BASE and call its last part SLUG (here `2026-12-30-the-salt-march`). The email also
links `youtube-details.txt`. Read it and `BASE/youtube-upload.json` before starting.

The files are:

- `motivational_video.mp4` (main film), `thumbnail.jpg`
- `teaser_short.mp4` (Short), `short_thumbnail.jpg`
- `thumbnail_es.jpg`, `thumbnail_pt.jpg`, `thumbnail_hi.jpg`, `thumbnail_id.jpg`,
  `thumbnail_de.jpg`, `thumbnail_fr.jpg` (whichever the email lists)
- `youtube-upload.json` and `youtube-details.txt`

`youtube-upload.json` holds everything to type in:

- `youtube_title`, `youtube_description`, `youtube_tags`, `youtube_comment` (main film)
- `shorts_title`, `shorts_description`, `shorts_tags`, `shorts_comment` (Short)
- `kind`: `event` or `person`
- `translations`: language code → `language`, `title`, `description`, `thumbnail`

If the JSON is missing, use `youtube-details.txt`. Copy the text exactly as it is, with no
rewording.

**Progress.** With a shell, keep it in `~/YouTube films/SLUG/studio-progress.json`. With
Chrome only, Studio itself is the record. On a rerun, open each video in Studio and skip
whatever is already set.

**Avoid duplicates.** Before uploading a video, open Studio › Content and search for its exact
title. If a video with that title already exists, use it and don't upload it again. Also check
`BASE/youtube-receipt.json`, which exists if the pipeline's API upload already ran: its
`main_id` and `short_id` are those videos.

## 1. Upload the main film

In Studio, choose **Create › Upload videos** and attach `motivational_video.mp4` with the
Chrome tools' file-upload ability, from `~/YouTube films/SLUG/` or the Downloads folder. If
the file can't be attached that way, stop and ask the person to choose this file in the
dialog, giving its name and folder. Then carry on.

On the **Details** step:

- **Title:** `youtube_title`. **Description:** `youtube_description`.
- **Thumbnail:** upload `thumbnail.jpg`.
- **Playlist:** open the Playlists list and read the channel's playlists. Choose a playlist
  only when you can tell it fits:
  - If the person has given playlist rules (in this chat, their saved preferences, or
    `~/YouTube films/playlists.md` when there's a shell), follow them first. For example:
    "event → Historic Events; person → Biographies; India → India's Story".
  - Otherwise, use a playlist whose name clearly matches the film's `kind`, such as one named
    for events or history for an `event` film, or for biographies or lives for a `person`
    film. Add a playlist that clearly matches the film's subject too (a country, an era, a
    theme), using the title, description and tags.
  - If nothing clearly fits, leave it empty. Don't guess, and don't create playlists. In the
    report, list the channel's playlists and ask which one this kind of film should go in.
    Once the person answers, save their rule (to `~/YouTube films/playlists.md` when there's
    a shell) and tell them, so later runs know it.
- **Audience:** "No, it's not made for kids".
- **Show more:**
  - **Paid promotion:** "No, my video doesn't include paid promotion".
  - **AI use: Yes.** This is the question "Was AI used to generate or edit your content...".
    The films use AI-generated pictures and narration, so it's always Yes.
  - **Tags:** `youtube_tags`, comma-separated. Enter every tag, not just the first one.
  - **Video language:** English (United States). **Title and description language:** English
    (United States). Studio leaves the second one on "Select" unless you set it, and the
    translations need it.
  - **Category:** Education.
  - Leave everything else at the channel's defaults: license, embedding, remixing,
    comments, automatic chapters and so on.

On **Video elements**, add the **end screen** described in step 1a. If the upload dialog
doesn't offer it, add it afterwards from the video's Details › End screen.
On **Checks**, note any copyright or other problem Studio reports.

### 1a. End screen (main film only)

The end screen covers the **last 10 seconds** of the film. It has two elements:

- **Subscribe:** the channel (Leap Lens)
- **Video: Best for viewer**

In Details › **End screen**, add both with **+ Element**. Then set each element's start to
the film's length minus 10 seconds and its end to the film's last frame. For a 7:16 film that
runs from 7:05 to the end. The time boxes are minutes:seconds:frames, so for a film that ends
at 7:15:29, enter 7:05:29 to 7:15:29. Put the two elements side by side so they don't overlap,
then **Save**. Shorts can't have end screens, so skip this for the Short.

On **Visibility**, choose **Schedule** and set **8:00 PM, India Standard Time** (see step 4
for the date). Save, then record the video id from its link (`youtu.be/ID`) in the progress
file.

## 2. Languages for the main film

Open the main film › **Languages** (or Subtitles › Languages). For each entry in
`translations`:

1. **Add language:** choose the language named by its code (es Spanish, pt Portuguese,
   hi Hindi, id Indonesian, de German, fr French, and so on).
2. Fill in that language's **title** and **description** from `translations`.
3. If the entry has a `thumbnail`, upload that file (for example `thumbnail_es.jpg`) as that
   language's thumbnail.
4. Publish or save that language.

If Studio offers no thumbnail for a language, record it as not done and carry on.

## 3. Upload the Short

Upload `teaser_short.mp4` the same way, with `shorts_title`, `shorts_description` and
`shorts_tags`, and the same audience, paid promotion, AI use, languages, category and playlist. No end screen.

- **Thumbnail:** upload `short_thumbnail.jpg`. If Studio doesn't take it until processing is
  done, come back to it once processing has finished.
- **Related video:** choose the main film.
- **Visibility:** schedule it for the same date and 8:00 PM IST.

Record its id.

## 4. When to release

The release is at **8:00 PM IST** (Asia/Kolkata) **the same day**, and never another day.
Get the current IST time with `TZ=Asia/Kolkata date`. If less than 15 minutes are left, or
8 PM has passed, leave both videos **Private** with no schedule and ask the person when to
release them. Make sure Studio's scheduler shows the India Standard Time zone. If it
doesn't, convert 8:00 PM IST to the time zone it does show.

Never choose **Public** (publish now). If scheduling fails, leave the video **Private** and
report why.

## 5. Comments

Studio won't take comments on a video until it's public.

- **If it's already past the release time and the videos are public:** on the main film's watch
  page, post `youtube_comment` as the channel and pin it (⋮ › Pin). Do the same with
  `shorts_comment` on the Short, if there is one. Before posting, check that the channel
  hasn't already posted it, and post each comment only once.
- **Otherwise:** leave the comments for later. Tell the person to run this skill again with the
  same message any time after 8:00 PM IST. That rerun will only post and pin the comments.

## 6. Check, then report

Open each video's Details page once more and check the title, schedule (date, 8:00 PM IST),
AI use set to Yes, not made for kids, paid promotion set to No, all tags, both language
fields, playlist and thumbnail. On the main film, also check that every language is listed
and that the end screen covers the last 10 seconds.

Reply in a few lines:

- The Studio link (`https://studio.youtube.com/video/ID/edit`) and watch link for each video
- When they go public
- Anything not done, with the reason, and whether the comments still need a rerun after
  8:00 PM IST

## Never

- Publish immediately, delete a video, or upload a second copy of a video
- Change the channel's settings, its other videos, or playlists other than adding these
  videos to one
- Retry a failed step more than once, or work around a Studio error. Report it instead.
