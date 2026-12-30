---
title: "TIL: What Synology's @eaDir directories are"
date: 2026-10-14
tags: ["synology","storage","nas","linux"]
categories: ["Homelab"]
---

If you've ever SSH'd into a Synology NAS (or pulled files off one and looked around), you've probably noticed a hidden `@eaDir` folder in every directory that has media in it. I'd always assumed it was a thumbnail cache and left it alone, which turns out to be roughly right — but they're a bit more than thumbnails.

`@eaDir` stands for extended attributes directory, and it's where DSM's indexing service keeps its per-folder metadata: generated thumbnails, EXIF data, video previews, and little resource-fork-style sidecar files (you'll see `@SynoResource` and `@SynoEAStream` entries in there). It's the Synology equivalent of macOS's `.DS_Store` or Windows' `Thumbs.db`: not user data, and DSM will rebuild it whenever it re-indexes the folder.

The practical upshot: when copying media off a NAS with `rsync` or `tar`, exclude `@eaDir` (and `.DS_Store`) so you're not dragging thousands of thumbnails along with your actual files.

```shell
rsync -av --exclude='@eaDir' --exclude='.DS_Store' /volume1/Media/ /srv/arr/data/media/
```

Deleting them is safe too, though if you're low on space on the NAS it's worth remembering DSM will just recreate them on the next indexing pass.
