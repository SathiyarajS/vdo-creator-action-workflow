# YT upload automation: privacy policy

Last updated: 1 January 2027

YT upload automation is a personal tool used only by its owner to upload their own videos to their own YouTube channel. It has no other users.

## Use of YouTube

This tool uses YouTube API Services. By using it, its user agrees to the [YouTube Terms of Service](https://www.youtube.com/t/terms). Google's handling of data is described in the [Google Privacy Policy](https://policies.google.com/privacy).

With the owner's permission, the tool uploads videos, sets their details, translations, thumbnails and playlists, posts comments on them, and reads back their processing and privacy status.

## What is stored

- **Sign-in token:** kept as an encrypted GitHub secret and used only to act on the owner's channel.
- **Upload records** (such as video IDs, playlist and release time): kept in the owner's Azure storage beside the video files. Anyone who has a file's exact link can open it. The records hold no passwords, sign-in tokens or viewer data.

The tool collects no data from viewers or anyone else. It uses no cookies, shows no ads, and doesn't sell or share data.

## Deletion and removing access

- Upload records are deleted automatically with the video files, no later than the first film run after they are 28 days old. The owner can delete them sooner from the storage account.
- The owner can remove the tool's access at any time at [Google's security settings](https://myaccount.google.com/permissions). The saved token then stops working, and the owner deletes it from the GitHub secrets.

## Contact

Open an issue in [this repository](https://github.com/SathiyarajS/vdo-creator-action-workflow/issues).
