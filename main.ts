// A world-news front page for Friday 27 November 2026.
//
// The image is entry.png beside this file, drawn in this session by
// draw_news.py (Python + PIL, shapes only, no photos, no network).
// It sums up the day's world news: tankers hit by mines in the
// Strait of Hormuz and Houthi strikes on Saudi oil sites (lead),
// Russia's missile strike on Kyiv and Ukraine's Blysk laser first,
// UK net migration falling to 77,000, Ebola passing 12,000 cases
// in Congo, and Thanksgiving storms across America. The date is
// named in the masthead. This program just copies the image to
// /output/entry.png.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(out, 'entry.png'));
