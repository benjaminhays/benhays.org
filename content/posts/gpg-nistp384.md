---
title: "Rotating my GPG keys to NIST P-384"
date: 2026-12-30
draft: true
toc: true
images:
tags:
  - Security
  - Cryptography
  - OpenPGP
---

## Introduction

I finally sat down and rebuilt my OpenPGP setup this week. My old key was generated back in August 2024, likely while I was following the first tutorial that looked reasonable: an Ed25519 primary with a single cv25519 encryption subkey, all of it sitting in `~/.gnupg` on my laptop, with an expiry date out in 2030. It never gave me any trouble, but it also wasn't a setup I had actually thought through, and I wanted the subkeys on hardware with a much shorter expiry.

The new key is `nistp384` with three subkeys on a YubiKey 5, and it expires in a year.

## The new key

```
pub   nistp384 2026-12-30 [SC] [expires: 2027-12-30]
      B41CA04229133E2D06303CEC332B27217573D41D
uid           [ultimate] Benjamin Hays <ben@benhays.org>
sub   nistp384 2026-12-30 [E] [expires: 2027-12-30]
sub   nistp384 2026-12-30 [S] [expires: 2027-12-30]
sub   nistp384 2026-12-30 [A] [expires: 2027-12-30]
```

The primary certify/sign key stays in software, in `~/.gnupg` on my laptop behind a passphrase. The three subkeys (encryption, signing, authentication) were generated on the YubiKey, so their private halves can't be exported; using them means plugging in the card and entering a PIN. Authentication is probably the slot I'll use the least, though having it populated is handy for SSH when I feel like dealing with gpg-agent's ssh support. Signing is the one I use every day, since it covers Git commits and tags.

For Git, the change ended up being a single line:

```shell
git config --global user.signingkey B41CA04229133E2D06303CEC332B27217573D41D
```

## The old key

My previous key was:

```
pub   ed25519 2024-08-11 [SC] [expires: 2030-08-10]
      FA1E8761CF3324688729EC56CE14B8B296ABEFB1
sub   cv25519 2024-08-11 [E] [expires: 2030-08-10]
```

I retired it on December 30th, the same day the new one was created. It wasn't compromised, so I didn't sign a revocation certificate; it's just no longer in my keyring and no longer being used. It's recorded under "Previous keys" in [crypto.txt](https://benhays.org/crypto.txt), and if you still have it lying around, importing the new key and checking the fingerprint below is all you need to do.

## Why NIST P-384?

I can hear how this sounds. In my [post about SSH configuration](/posts/ssh/) I spent a section on NIST P-curves, [SafeCurves](https://safecurves.cr.yp.to/)[^1], and the unexplained seeds, and then recommended disabling P-curves in `sshd_config`. Past me would probably have opinions about present me.

The difference is what the key has to do. With SSH, the curve is negotiated fresh for every connection, so turning off P-curves costs me essentially nothing; Curve25519 is supported by every client I'm going to talk to, and on the merits it's the better curve. An OpenPGP key is closer to an identity document: it has to keep working for years, against whatever version of GnuPG the other end happens to be running, and the smartcard has to be able to generate it and hold it on-card. The YubiKey's OpenPGP applet can do Ed25519 these days (firmware 5.2.3 and later), but P-256 and P-384 are what it has supported longest and what every card, library, and old installation I've run into understands. P-384 also has a comfortable security margin, and it's on the approved list for the environments that keep approved lists.

I'm not going to argue that this is the maximally paranoid choice. It's a practical trade for an identity key: compatibility and hardware support now, in exchange for a curve I still have some reservations about. The 12-month expiry is what makes it acceptable. I'm not committing to P-384 until 2030, I'm committing to it until next December, and if something makes me want to change that, the rotation is one afternoon of work (this one was).

## crypto.txt

While doing the rotation I also put up a signed summary of my contact and key information at [benhays.org/crypto.txt](https://benhays.org/crypto.txt). It's a clear-signed plain text file listing my contact methods, the current OpenPGP key, and the previous keys. The idea is borrowed from security.txt[^2]: one canonical, signed place to look, instead of hoping a keyserver has the right thing or that I updated every profile. The signature is from the new key's signing subkey, so verifying the file also exercises the exact part of the key you'll be using.

The up to date key itself is at [benhays.org/key.asc](https://benhays.org/key.asc), and it's also being pushed to keys.openpgp.org.

## Verifying

If you want to check any of this for yourself:

```shell
curl -sO https://benhays.org/key.asc
curl -sO https://benhays.org/crypto.txt
gpg --show-keys --with-fingerprint key.asc
gpg --import key.asc
gpg --verify crypto.txt
```

The fingerprint to compare against is:

```
B41C A042 2913 3E2D 0630 3CEC 332B 2721 7573 D41D
```

and `gpg --verify` on crypto.txt should report a good signature from the signing subkey. If you spot anything wrong with the setup, or you've got a convincing argument that I should have stayed on Curve25519, feel free to email me. The old address still works.

[^1]: https://safecurves.cr.yp.to/
[^2]: https://www.rfc-editor.org/rfc/rfc9116
