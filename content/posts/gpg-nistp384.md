---
title: "Rotating my GPG keys to NIST P-384"
date: 2026-12-30
draft: false
toc: false
images:
tags:
  - Security
  - Cryptography
  - OpenPGP
---

## Introduction

I finally sat down and rebuilt my GPG setup this week. My old key was generated back in 2024: a simple ed25519 with an expiry date out in 2030. It never gave me much trouble, but some recent developments encouraged me to try something else.

The new key is `nistp384`, stored on a hardware cryptographic device. It should expire in a year.

```
pub   nistp384 2026-12-30 [SC] [expires: 2027-12-30]
      B41CA04229133E2D06303CEC332B27217573D41D
uid           [ultimate] Benjamin Hays <ben@benhays.org>
sub   nistp384 2026-12-30 [E] [expires: 2027-12-30]
sub   nistp384 2026-12-30 [S] [expires: 2027-12-30]
sub   nistp384 2026-12-30 [A] [expires: 2027-12-30]
```

My previous key was:

```
pub   ed25519 2024-08-11 [SC] [expires: 2030-08-10]
      FA1E8761CF3324688729EC56CE14B8B296ABEFB1
sub   cv25519 2024-08-11 [E] [expires: 2030-08-10]
```

I retired it on December 30th, the same day the new one was created. It wasn't compromised, so I didn't sign a revocation certificate; it's just no longer in my keyring and no longer being used. It's recorded under "Previous keys" in [crypto.txt](https://benhays.org/crypto.txt).

## Why P-384?

In my [post about SSH configurations](/posts/ssh/) I spent a section on NIST P-curves, [SafeCurves](https://safecurves.cr.yp.to/)[^1], and the unexplained seeds, and then recommended disabling P-curves in `sshd_config`.

Unfortunately recent events[^2] have forced me to reconsider my choice of algorithms. I don't have much to say publicly about the rumors, but I will simply say that I would rather be safe than sorry.

[^1]: https://safecurves.cr.yp.to/
[^2]: https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html
