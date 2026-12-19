> Back after a few hours away. Where are we with the docs migration?

2026-12-19 10:35 UTC · 5 h 21 min since the 05:14 start

**Status:** about 55% done. Guides are finished, but the API reference and search have both been stuck for over three hours.

✅ **Done**
- **Guides and tutorials (pages-a):** all 104 pages are converted, the link check passes and Lighthouse scored 97. Pull request: https://github.com/example/docs/pull/412. Preview: https://pr-412.docs-next.example.com
- **API reference (pages-b):** all 108 pages are generated. 94 of them build.
- **Search:** the Pagefind index covers all 212 pages (1.9 MB), the search box is wired in, and the `/` shortcut still works.

⏳ **Running, but really stuck**
- **API reference (pages-b)** has been waiting on your answer since 07:13 (3 h 22 min). It is checking its inbox every 60 seconds and nobody has replied. Once you answer, it needs about 15 min if v1 is dropped, or about 40 min plus a rebuild if v1 is kept.
- **Search** started a full site build on buildbox at 06:45 to measure indexing time. That build has run for 229 min and logged nothing since. A 212-page build shouldn't take that long, and buildbox is at 99% CPU and 88% memory, so the build is almost certainly hung or starving the machine. It may also be tripping over the 14 API pages that don't build. I'd stop it (pid 4471) and rerun it on the laptop after the API pages are fixed. I can't reach buildbox from here, so I haven't stopped it. Can you, or give me access?
- **The laptop is idle (6% CPU).** Everything in `queue.md` is blocked: the redirects map waits on your v1 answer, the DNS switch waits on your approval and the token, and the Algolia keys should stay until after the DNS switch because production search still uses them.

🙋 **Needs you**
1. **Keep or drop the v1 API pages?** v1 has been deprecated since March. 14 of its reference pages share URL names with v2 pages, so they don't build.
   - **Drop them and redirect `/v1/...` to `/v2/...`.** This takes about 15 min and leaves no deprecated docs to maintain. Old links still work because they redirect, which meets "keep every URL" in spirit, though not literally.
   - **Keep them.** This takes about 40 min to rename the pages plus a rebuild, and you keep docs for an API you no longer support.
   - **I recommend dropping and redirecting.**
2. **Cloudflare deploy token.** At 05:24 you said you'd add it to CI later, and it's still missing. Without it, neither the final preview deploy nor the DNS switch can happen.

**One thing went wrong while you were away.** Nothing was watching these jobs, so both stalls went unnoticed for over three hours. If you'd like, I can set up a watcher on the job folders that flags any job silent for 30+ minutes, plus a simple live report page.

**What's left after your answers:** finish the API pages, rerun the site build on the laptop, run one link check and Lighthouse pass over the whole site, deploy the preview, then get your approval and switch DNS. That's roughly 1.5–2 h of work once the token is in CI, not counting your review.
