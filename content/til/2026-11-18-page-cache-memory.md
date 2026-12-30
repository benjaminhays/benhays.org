---
title: "TIL: \"Used\" memory includes page cache"
date: 2026-11-18
tags: ["linux","proxmox","monitoring","virtualization"]
categories: ["Homelab"]
---

Looking at Proxmox's memory graph for one of my VMs, I noticed it reporting ~92% of 8 GiB "used" — but inside the guest, `free -h` showed only 2.5 GiB actually in use and over 5 GiB available. It turns out both numbers are right; they just mean different things.

The guest kernel isn't wasting that memory: it's using the free RAM as page cache (`buff/cache` in `free`), keeping file contents and disk blocks around in case they're needed again. That cache is reclaimable — the kernel gives it up immediately when an application asks for memory — so it's counted under "available", not really under "used".

The hypervisor has no way to tell the difference, though. Proxmox just sees the guest's used RAM growing, page cache included, and reports it as used. This is normal Linux behaviour (`available` is the number to read, not `used`), and it's why memory alerts should be based on `MemAvailable` rather than raw usage — otherwise every VM looks like it's about to OOM when it's actually fine.

If you do want to see the number drop for testing, `echo 3 > /proc/sys/vm/drop_caches` flushes the caches (requires root).
