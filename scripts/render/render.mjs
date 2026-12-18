// Renders the looping satin images used in the README. Needs Google Chrome and img2webp (brew install webp).
//   node scripts/render/render.mjs [name ...]
import { createServer } from "node:http";
import { spawn, execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync, statSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "../..");
const CHROME = process.env.CHROME ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const mist = "#a9adb8", SET = "s2"; // keep SET the same as in scripts/art.py

const satin = (name, w, h, frames, o) => ({ name, w, h, frames, ms: 100, q: 60, radius: 40, hue: .6, fold: 1, start: 0, dim: .8, shade: .8, ...o });
const panel = (name, hue, fold, start, big, cap) => satin(name, 1280, 300, 64, { ms: 120, q: 46, hue, fold, start, radius: 24, text: [{ t: big, x: 40, y: 204, s: 112, ls: -.055 }, { t: cap, x: 45, y: 256, s: 27, f: mist, ls: -.01 }] });

const JOBS = [
  satin("hero", 1692, 600, 200, { ms: 80, q: 60, start: 1.1, dim: 1, shade: .75, text: [{ t: "Ishan Gite", x: 52, y: 488, s: 190, ls: -.06 }, { t: "Building the layer everyone else imports.", x: 62, y: 550, s: 37, f: mist }] }),
  satin("close", 1692, 290, 100, { start: 3.0, fold: 1.5, hue: .58, shade: .8, text: [{ t: "gite.ishan@gmail.com", x: 52, y: 226, s: 94, ls: -.055 }] }),
  { name: "marks", kind: "terrain", w: 1692, h: 800, frames: 110, ms: 110, q: 44, radius: 40, text: [{ t: "64,474 marks", x: 52, y: 116, s: 80, ls: -.055 }, { t: "What private lenders said their loans were worth", x: 56, y: 166, s: 30, f: mist }] },
  panel("trapdoor", .02, 1.0, 2.6, "99 or 89", "One loan, one day, two lenders"),
  panel("thanatos", .78, 1.35, .4, "48 to 0", "Runs where a planted number got published"),
  panel("strata", .52, 1.7, 3.4, "71 microseconds", "Median search of 20,000 vectors on a laptop"),
  panel("ragnarok", .66, .8, 5.0, "0 of 74", "Attacks that landed in its own test suite"),
  panel("quasar", .12, 1.15, 1.6, "+4.1 years", "Simulated fleet life against its earlier scheduler"),
  panel("kavach", .40, .9, 4.2, "One pause", "The owner can still pay. The scammer loses the rush."),
  panel("btree", .30, 1.25, 2.1, "4,096 bytes", "One page of the tree, as it sits on disk"),
];

const want = process.argv.slice(2);
for (const job of JOBS.filter(j => !want.length || want.includes(j.name))) {
  const dir = mkdtempSync(join(tmpdir(), "silk-"));
  let finish; const done = new Promise(r => finish = r);
  const types = { ".html": "text/html", ".js": "text/javascript", ".woff2": "font/woff2" };
  const server = createServer((req, res) => {
    const body = [];
    req.on("data", d => body.push(d)).on("end", () => {
      const m = req.url.match(/^\/frame\/(\d+)$/);
      if (req.url === "/job") return res.end(JSON.stringify(job));
      if (m && req.method === "POST") writeFileSync(join(dir, m[1].padStart(4, "0") + ".png"), Buffer.concat(body));
      else if (req.url === "/done") finish();
      else try { const f = join(root, normalize(new URL(req.url, "http://x").pathname)); res.setHeader("content-type", types[extname(f)] ?? "application/octet-stream"); return res.end(readFileSync(f)); } catch { res.statusCode = 404; }
      res.end();
    });
  });
  await new Promise(r => server.listen(0, "127.0.0.1", r));
  const chrome = spawn(CHROME, ["--headless=new", `--user-data-dir=${join(dir, "profile")}`, "--no-first-run", "--use-angle=metal", `http://127.0.0.1:${server.address().port}/scripts/render/render.html`], { stdio: "ignore" });
  const gone = new Promise(r => chrome.on("exit", r));
  const ok = await Promise.race([done.then(() => true), new Promise(r => setTimeout(r, 240000, false))]);
  chrome.kill(); await gone; server.close(); server.closeAllConnections();
  if (!ok) throw new Error(`${job.name}: the browser never finished`);
  const out = join(root, `assets/${SET}/satin`, job.name + ".webp"); mkdirSync(dirname(out), { recursive: true });
  const files = Array.from({ length: job.frames }, (_, i) => join(dir, String(i).padStart(4, "0") + ".png"));
  execFileSync("img2webp", ["-loop", "0", "-kmin", "0", "-kmax", "1", "-lossy", "-q", String(job.q), "-m", "4", "-d", String(job.ms), ...files, "-o", out]);
  rmSync(dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
  console.log(job.name, (statSync(out).size / 1e6).toFixed(2), "MB");
}
