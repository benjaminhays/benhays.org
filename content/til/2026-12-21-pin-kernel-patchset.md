---
title: "TIL: Pin your kernel patchset to the kernel series"
date: 2026-12-21
tags: ["linux","kernel","arch","packaging"]
categories: ["Linux"]
---

Building the T2 Mac kernel package (`linux-t2-arch`) broke recently, and it was a good reminder of how patch series work: the PKGBUILD tracked the `linux-t2-patches` repo at `main`, and upstream moved `main` to kernel 7.4 while Arch was still on 7.3.11. The 7.4 patch set uses `devm_kzalloc_obj()`, which doesn't exist in 7.3, so `prepare()` died at hunk #14 of `3001-treewide-Add-backend-for-macsmc.patch`.

A patch series is written against a specific kernel version — it isn't a floating dependency. If you track a branch that moves with upstream's development, your build will break the moment that branch jumps ahead. The fix was to resolve the patch commit by kernel series (7.3.11 → a specific commit, 7.4 → `main`) instead of always tracking `main`.

The other half of the problem: some patches in a series become redundant once the kernel catches up. A patch that's already upstream fails to apply forward — but it will usually reverse-apply cleanly, which gives you an easy way to detect and skip it without editing the series by hand:

```shell
patch -R --dry-run -p1 < patchfile && echo "already upstream, skipping"
```

Good packaging hygiene all around: pin your patch sources, and don't assume every patch in a series is still needed.
