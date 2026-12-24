// Checks the built site. Run from the repository root:
//   node --test site/tests/site.test.js
import { execFileSync } from "node:child_process";
import { existsSync, mkdtempSync, readdirSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { after, before, describe, it } from "node:test";
import assert from "node:assert/strict";
import { fileURLToPath } from "node:url";

const siteDir = join(dirname(fileURLToPath(import.meta.url)), "..");
const repoUrl = "https://github.com/jszmajda/lid";
const PAGES = { Home: "index.html", Start: "start/index.html", Examples: "examples/index.html", "Anti-patterns": "anti-patterns/index.html", Tour: "tour/index.html" };

let out;
const html = {};
let css;

before(() => {
  out = mkdtempSync(join(tmpdir(), "lid-site-"));
  execFileSync("npx", ["eleventy", `--output=${out}`], { cwd: siteDir, stdio: "pipe" });
  for (const [name, file] of Object.entries(PAGES)) html[name] = readFileSync(join(out, file), "utf8");
  css = readFileSync(join(out, "assets/css/main.css"), "utf8");
});

after(() => {
  if (out) rmSync(out, { recursive: true, force: true });
});

const text = (fragment) => fragment.replace(/<[^>]+>/g, " ").replace(/&#39;|&rsquo;/g, "'").replace(/&quot;|&ldquo;|&rdquo;/g, '"').replace(/&amp;/g, "&").replace(/\s+/g, " ").replace(/\s+([,.;:!?])/g, "$1").trim();
function section(id, page = html.Home) {
  const match = page.match(new RegExp(`<section[^>]*\\bid="${id}"[\\s\\S]*?<!-- /section:${id} -->`));
  assert.ok(match, `the page has a ${id} section`);
  return match[0];
}
const cards = (fragment) => [...fragment.matchAll(/<li class="step"[\s\S]*?<!-- \/step -->/g)].map((m) => m[0]);
const files = (fragment) => [...fragment.matchAll(/<figure class="file">\s*<figcaption>([\s\S]*?)<\/figcaption>/g)].map((m) => text(m[1]));
const nav = (page) => page.match(/<header class="nav-bar"[\s\S]*?<\/header>/)[0];
const footer = (page) => page.match(/<footer class="site-footer"[\s\S]*?<\/footer>/)[0];
const rule = (selector) => {
  const match = css.match(new RegExp(`(^|\\n)${selector.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\s*\\{([^}]*)\\}`));
  assert.ok(match, `the stylesheet has a rule for ${selector}`);
  return match[2];
};

describe("structure and navigation", () => {
  // @spec ONB-SITE-019
  it("has exactly the six top-level pages", () => {
    const labels = [...nav(html.Home).match(/<ul class="nav-links">[\s\S]*?<\/ul>/)[0].matchAll(/<a [^>]*>([^<]+)<\/a>/g)].map((m) => m[1].trim());
    assert.deepEqual(labels, ["Start", "Examples", "Research", "Anti-patterns", "Tour", "GitHub"]);
    assert.equal(existsSync(join(out, "logo-ideas")), false);
  });

  // @spec ONB-SITE-020
  it("links every page to the others and to the repository", () => {
    for (const page of Object.values(html)) {
      const n = nav(page);
      for (const href of ["/start/", "/examples/", "/research/", "/anti-patterns/", "/tour/", repoUrl]) assert.ok(n.includes(`href="${href}"`), href);
      assert.match(n, /<a class="home" href="\/"/);
    }
  });

  // @spec ONB-SITE-125
  it("shows the slab-I wordmark on its orange ground in every navigation", () => {
    for (const page of Object.values(html)) {
      const mark = nav(page).match(/<a class="home"[\s\S]*?<\/a>/)[0];
      assert.match(mark, /fill="#FF6B3D"/);
      assert.match(mark, /fill="#1A0F0A"/);
      assert.match(mark, /aria-label="LID home"/);
    }
  });

  // @spec ONB-SITE-126
  it("uses the flush-cut L as the favicon", () => {
    const icon = readFileSync(join(out, "assets/favicon.svg"), "utf8");
    assert.match(icon, /fill="#FF6B3D"/);
    assert.match(icon, /<clipPath/);
    assert.match(icon, /M23 24\.5H45V31\.5H23Z/, "the pointer starts flush with the stem");
    for (const page of Object.values(html)) assert.match(page, /<link rel="icon" href="\/assets\/favicon\.svg"/);
  });

  // @spec ONB-SITE-127
  it("keeps the navigation on screen with an Install button on every page", () => {
    assert.match(rule(".nav-bar"), /position:\s*sticky/);
    for (const page of Object.values(html)) assert.match(nav(page), /<a class="btn btn-go nav-install" href="\/#quickstart">Install<\/a>/);
  });

  // @spec ONB-SITE-128
  it("collapses the links into a Menu button on narrow screens, without JavaScript", () => {
    for (const page of Object.values(html)) {
      const menu = nav(page).match(/<details class="nav-menu">[\s\S]*?<\/details>/);
      assert.ok(menu, "the navigation has a details menu");
      assert.match(menu[0], /<summary[^>]*>[\s\S]*Menu[\s\S]*<\/summary>/);
      for (const href of ["/start/", "/examples/", "/anti-patterns/", "/tour/"]) assert.ok(menu[0].includes(`href="${href}"`));
    }
    assert.match(css, /@media \(max-width: 899px\) \{[^@]*\.nav-links \{ display: none; \}[^@]*\.nav-menu \{ display: block; \}/);
  });

  // @spec ONB-SITE-129
  it("draws the primary action as an orange pill and the secondary as an outlined pill", () => {
    const go = rule(".btn-go");
    assert.match(go, /background:\s*#FF6B3D/);
    assert.match(go, /color:\s*#1A0F0A/);
    assert.match(rule(".btn"), /border-radius:\s*999px/);
    assert.match(rule(".btn-ghost"), /border-color:\s*var\(--ink\)/);
    const ctas = section("hero").match(/<div class="ctas">[\s\S]*?<\/div>/)[0];
    assert.match(ctas, /class="btn btn-go" href="#quickstart"/);
    assert.match(ctas, /class="btn btn-ghost" href="https:\/\/github\.com\/jszmajda\/lid"/);
  });

  // @spec ONB-SITE-130
  it("loads Geologica and Spline Sans Mono from Bunny Fonts", () => {
    for (const page of Object.values(html)) assert.match(page, /fonts\.bunny\.net\/css\?family=geologica[^"]*spline-sans-mono/);
    assert.match(css, /--sans:\s*"Geologica"/);
    assert.match(css, /--mono:\s*"Spline Sans Mono"/);
  });

  // @spec ONB-SITE-142
  it("requests each typeface at regular, bold, and every weight the style sheet sets for it", () => {
    const named = { normal: 400, bold: 700 };
    const weightsIn = (rule) => [...rule.matchAll(/font-weight:\s*(\d{3}|normal|bold)\b|font:\s*(\d{3})\b/g)].map((m) => named[m[1]] ?? Number(m[1] ?? m[2]));
    const sans = new Set([400, 700]), mono = new Set([400, 700]);
    for (const [rule] of css.matchAll(/[^{}]*\{[^{}]*\}/g)) {
      for (const weight of weightsIn(rule)) {
        sans.add(weight);
        if (/var\(--mono\)/.test(rule)) mono.add(weight);
      }
    }
    for (const page of Object.values(html)) {
      const href = page.match(/href="(https:\/\/fonts\.bunny\.net\/css\?[^"]+)"/)[1].replace(/&amp;/g, "&");
      // Bunny Fonts' own syntax: family=name:400,700|name:400,700. It ignores Google Fonts' wght@ form.
      const requested = Object.fromEntries(new URL(href).searchParams.get("family").split("|").map((part) => {
        const [name, weights = ""] = part.split(":");
        return [name, new Set(weights.split(",").map(Number))];
      }));
      for (const [name, needed] of [["geologica", sans], ["spline-sans-mono", mono]]) {
        for (const weight of needed) assert.ok(requested[name]?.has(weight), `${name} at ${weight} is not requested`);
      }
    }
  });

  // @spec ONB-SITE-131
  it("signs every footer with the icon, the author, the license, and the segment's docs", () => {
    for (const page of Object.values(html)) {
      const f = footer(page);
      assert.match(f, /<svg class="icon"/);
      assert.match(f, /Jess Szmajda/);
      assert.match(f, /MIT/);
      assert.ok(f.includes(`${repoUrl}/blob/main/docs/intent/onboarding/marketing-site/marketing-site-design.md`));
      assert.ok(f.includes(`${repoUrl}/blob/main/docs/intent/onboarding/marketing-site/marketing-site-specs.md`));
    }
  });

  // @spec ONB-SITE-140
  it("links into the repository only at paths that exist", () => {
    const repoDir = join(siteDir, "..");
    const pages = [];
    const walk = (dir) => {
      for (const name of readdirSync(dir, { withFileTypes: true })) {
        const path = join(dir, name.name);
        if (name.isDirectory()) walk(path);
        else if (name.name.endsWith(".html")) pages.push(path);
      }
    };
    walk(out);
    const broken = [];
    for (const file of pages) {
      for (const m of readFileSync(file, "utf8").matchAll(/https:\/\/github\.com\/jszmajda\/lid\/(?:blob|tree)\/main\/([^"'#?\s<>)]+)/g)) {
        if (!existsSync(join(repoDir, decodeURIComponent(m[1])))) broken.push(`${file.slice(out.length)} → ${m[1]}`);
      }
    }
    assert.deepEqual(broken, []);
  });
});

describe("home page", () => {
  // @spec ONB-SITE-007, ONB-SITE-064
  it("orders its sections around one request", () => {
    const ids = [...html.Home.matchAll(/<section[^>]*\bid="([a-z]+)"/g)].map((m) => m[1]);
    assert.deepEqual(ids, ["hero", "gap", "narrowing", "change", "check", "time", "teams", "quickstart", "experimental", "ecosystem", "paths"]);
  });

  // @spec ONB-SITE-002, ONB-SITE-060
  it("answers the question in two short paragraphs", () => {
    const hero = section("hero");
    assert.doesNotMatch(hero.match(/<div class="hero-text">[\s\S]*?<div class="ctas">/)[0], /<ul|<ol/, "no list of fragments under the h1");
    const paras = [...hero.matchAll(/<p class="lede">([\s\S]*?)<\/p>/g)].map((m) => text(m[1]));
    assert.equal(paras.length, 2);
    assert.match(paras[0], /best guess/);
    assert.match(paras[0], /won't remember why/);
    assert.match(paras[1], /^With LID \(Linked-Intent Development\)/);
    assert.match(paras[1], /review each step/);
    assert.match(paras[1], /agent asks about the choices you'd care about and haven't mentioned/);
    assert.match(paras[1], /Much of it is what you'd type into the chat anyway, and LID keeps it where your agent can find it next time\.$/);
    for (const p of paras) assert.doesNotMatch(p, /\b(HLD|LLD|EARS|DAG|arrow)\b|[A-Z]+-\d{3}/);
  });

  // @spec ONB-SITE-111
  it("shows the finished rings in the hero, without labels", () => {
    const svg = section("hero").match(/<svg[^>]*class="rings-svg"[\s\S]*?<\/svg>/);
    assert.ok(svg, "the hero has a static rings drawing");
    assert.doesNotMatch(svg[0], />(HLD|LLD|tenet|TRIAL-003)</);
    assert.match(svg[0], /class="code"/);
  });

  // @spec ONB-SITE-133
  it("sets the hero drawing small beside the h1 on narrow screens", () => {
    const narrow = css.match(/@media \(max-width: 979px\) \{\s*\.hero \{[\s\S]*?\n\}/);
    assert.ok(narrow, "a narrow-screen hero layout");
    const block = narrow[0];
    assert.match(block, /\.hero-text \{[^}]*display:\s*contents/, "the h1 joins the hero's own grid");
    assert.match(block, /\.hero h1 \{[^}]*grid-area:\s*1 \/ 1/, "the h1 sits in the first row");
    assert.match(block, /\.hero-rings \{[^}]*grid-area:\s*1 \/ 2/, "the drawing sits beside it");
    const vw = block.match(/\.hero-rings \{[^}]*width:\s*clamp\([^,]+,\s*(\d+)vw/);
    assert.ok(vw && Number(vw[1]) <= 33, "the drawing takes at most a third of the screen");
  });

  // @spec ONB-SITE-099, ONB-SITE-103
  it("shows the gap: one request and the decisions it leaves open", () => {
    const gap = text(section("gap"));
    assert.match(section("gap"), /<div class="bubble">[\s\S]*Give new users a 30-day free trial\./);
    for (const decision of ["When the trial starts", "What happens when it ends", "Second trials", "When exactly day 30 ends"]) assert.ok(gap.includes(decision), decision);
  });

  // @spec ONB-SITE-100
  it("names the Tokyo signup", () => {
    assert.match(text(section("gap")), /11 p\.m\. on the 1st, in Tokyo/);
  });

  // @spec ONB-SITE-067
  it("says why green tests miss a misreading", () => {
    assert.match(text(section("gap")), /green tests/i);
    assert.match(text(section("gap")), /same guess/);
  });

  // @spec ONB-SITE-101, ONB-SITE-102
  it("narrows the request through six cards, each level a file in the project", () => {
    const c = cards(section("narrowing"));
    assert.equal(c.length, 6);
    assert.match(c[0], /<div class="bubble">[\s\S]*Give new users a 30-day free trial\./);
    assert.match(text(c[1]), /New users can try the app free for 30 days before they pay\./);
    assert.match(text(c[2]), /Customer delight over perfect cost management\./);
    assert.match(text(c[3]), /The trial ends 720 hours after signup\./);
    for (const id of ["TRIAL-001", "TRIAL-002", "TRIAL-003"]) assert.ok(text(c[4]).includes(id));
    assert.match(c[5], /@spec <span[^>]*>TRIAL-003<\/span>/);
    assert.deepEqual(files(section("narrowing")), ["docs/high-level-design.md", "docs/high-level-design.md", "docs/intent/trial/trial-design.md", "docs/intent/trial/trial-specs.md", "tests/trial.test.ts"]);
  });

  // @spec ONB-SITE-104
  it("writes the tenet as a preference between two good options", () => {
    const tenet = text(cards(section("narrowing"))[2]);
    assert.ok(tenet.includes("Customer delight over perfect cost management. When a choice could go either way, we lean toward the customer."));
    assert.match(tenet, /could reasonably (choose|pick) the other side/);
  });

  // @spec ONB-SITE-105
  it("writes every requirement in an EARS pattern", () => {
    const lines = [section("narrowing"), section("change")]
      .flatMap((s) => [...s.matchAll(/<b>(TRIAL-\d{3})<\/b>: ([^\n]*)/g)].map((m) => text(m[2])));
    assert.ok(lines.length >= 4);
    const ears = /^(The system shall|When [^,]+, the system shall|While [^,]+, the system shall|Where [^,]+, the system shall|If [^,]+, then the system shall) [^.]+\.$/;
    for (const line of lines) assert.match(line, ears);
  });

  // @spec ONB-SITE-145
  it("shows the agent asking about a choice nothing settles, before any test", () => {
    const rules = text(cards(section("narrowing"))[4]);
    assert.match(rules, /choices you'd care about that nothing written settles/);
    assert.match(rules, /second trial/);
    assert.match(rules, /asks you before it writes any tests/);
    assert.match(rules, /your answer goes in the design/);
  });

  // @spec ONB-SITE-106
  it("opens the change explainer by owning the volume", () => {
    const head = text(section("change").match(/<header class="sec-head">[\s\S]*?<\/header>/)[0]);
    assert.match(head, /a lot to write down/);
    assert.match(head, /pays off when you change your mind/);
  });

  // @spec ONB-SITE-107, ONB-SITE-103
  it("follows one change through four cards", () => {
    const c = cards(section("change"));
    assert.equal(c.length, 4);
    assert.match(c[0], /<div class="bubble">[\s\S]*End trials at midnight in each user's own time zone\./);
    assert.match(text(c[1]), /still hold/);
    assert.match(c[2], /<ol class="drafts">/);
    assert.match(text(c[3]), /TRIAL-003/);
  });

  // @spec ONB-SITE-146
  it("says what happens when a change contradicts a level above it", () => {
    assert.match(text(cards(section("change"))[1]), /contradicts one of them and you may not have meant it to, the agent shows you both sides and asks which is right/);
  });

  // @spec ONB-SITE-108
  it("shows the drafts as numbered options, with the reasons below", () => {
    const card = cards(section("change"))[2];
    const options = [...card.match(/<ol class="drafts">([\s\S]*?)<\/ol>/)[1].matchAll(/<li class="draft[^"]*"[^>]*>([\s\S]*?)<\/li>/g)].map((m) => text(m[1]));
    assert.equal(options.length, 2);
    assert.match(options[0], /midnight on day 30, in the user's time zone\.$/);
    assert.match(options[1], /first midnight, in the user's time zone, after 720 hours\.$/);
    for (const option of options) assert.doesNotMatch(option, /tenet|approve/i, "the options hold only the drafts");
    const why = text(card.match(/<p class="why">[\s\S]*?<\/p>/)[0]);
    assert.match(why, /tenet rules it out/);
    assert.match(why, /approve/);
  });

  // @spec ONB-SITE-109
  it("changes only TRIAL-003", () => {
    const last = text(cards(section("change"))[3]);
    assert.match(last, /TRIAL-003: When the user's local time first reaches midnight after 720 hours from signup, the system shall end the trial\./);
    assert.match(last, /TRIAL-001 and TRIAL-002 still hold/);
  });

  // @spec ONB-SITE-110, ONB-SITE-003
  it("plays the recording after the change explainer's cards", () => {
    const change = section("change");
    const steps = change.lastIndexOf("<!-- /step -->");
    const recording = change.indexOf("asciinema.org/a/");
    assert.ok(steps > 0 && recording > steps);
    const after = text(change.slice(steps));
    assert.match(after, /Watch Claude Code make the same change/);
    assert.match(after, /working time is sped up/);
    assert.match(after, /each pause for review plays at full speed/);
  });

  // Pins the site's reliance on the take the recorder leaves (`cascade-recording` § A take, § Timing,
  // § What a take leaves; ONB-REC-033, ONB-REC-037, ONB-REC-047): the embed loads a recording that
  // carries the title a take's recording carries (033), from a take that completed (037, `outcome`), and
  // opens on the poster frame the take's log names (047, `poster`). That the take is of the change
  // explainer's own request is this page's requirement (ONB-SITE-003), checked against the request the
  // take's log records it typed (037, `request`). The poster's form is the recorder's to keep (its own
  // tests check it); the page passes it on.
  // @spec ONB-SITE-003, ONB-SITE-134
  it("embeds the committed recording of the change explainer's change", () => {
    const recordings = join(siteDir, "recordings");
    const log = JSON.parse(readFileSync(join(recordings, "cascade.take.json"), "utf8"));
    const id = log.published_url.match(/^https:\/\/asciinema\.org\/a\/([A-Za-z0-9]+)$/)[1];
    const embed = section("change").match(new RegExp(`<script[^>]*src="https://asciinema\\.org/a/${id}\\.js" id="asciicast-${id}"[^>]*>`));
    assert.ok(embed, `The home page (marketing-site) does not load the recording the take's log was uploaded to, ${log.published_url} (ONB-SITE-134)`);
    assert.ok(embed[0].includes(`data-poster="${log.poster}"`),
      `The home page (marketing-site) does not open the recording on the poster frame the take's log names, ${log.poster} (cascade-recording, ONB-REC-047)`);
    const header = JSON.parse(readFileSync(join(recordings, "cascade.cast"), "utf8").split("\n")[0]);
    const specs = readFileSync(join(siteDir, "..", "docs/intent/onboarding/cascade-recording/cascade-recording-specs.md"), "utf8");
    const title = specs.match(/\*\*ONB-REC-033\*\*[^\n]*?the title \\?"(.+?)\\?"/)?.[1];
    assert.ok(title, "ONB-REC-033 states the title a take's recording carries");
    assert.equal(header.title, title,
      `The home page (marketing-site) embeds a recording whose title is not the one a take's recording carries (cascade-recording, ONB-REC-033)`);
    const bubble = section("change").match(/<div class="bubble"><span class="who">[^<]*<\/span><p>([\s\S]*?)<\/p>/);
    assert.ok(bubble, "the change explainer shows its request in a bubble");
    assert.equal(log.request, text(bubble[1]),
      `The home page (marketing-site) embeds a take of a request other than the one its change explainer shows (ONB-SITE-003)`);
    assert.equal(log.outcome.complete, true);
  });

  // @spec ONB-SITE-112
  it("keeps each explainer's drawing in view", () => {
    assert.match(rule(".scrolly-fig"), /position:\s*sticky/);
    assert.match(css, /@media \(min-width: 900px\) \{\s*\.scrolly \{[^}]*grid-template-columns/);
  });

  // @spec ONB-SITE-116, ONB-SITE-117
  it("reads in full and shows finished drawings without JavaScript", () => {
    for (const id of ["narrowing", "change"]) {
      const s = section(id);
      const svg = s.match(/<svg[^>]*class="rings-svg"[\s\S]*?<\/svg>/);
      assert.ok(svg, `${id} has a static drawing`);
      assert.match(svg[0], /<title[^>]*>[^<]+<\/title>/);
      assert.match(svg[0], /<desc[^>]*>[^<]+<\/desc>/);
      assert.match(svg[0], /class="code"/);
      for (const card of cards(s)) assert.doesNotMatch(card, /\shidden[\s>=]|display:\s*none/);
    }
    assert.match(section("change").match(/<svg[^>]*class="rings-svg"[\s\S]*?<\/svg>/)[0], /draft|TRIAL-003/);
  });

  // @spec ONB-SITE-045, ONB-SITE-056
  it("shows one search finding the requirement, the test, and the code", () => {
    const check = section("check");
    const grep = text(check.match(/<pre class="grep">[\s\S]*?<\/pre>/)[0]);
    assert.match(grep, /grep -r TRIAL-003/);
    for (const path of ["docs/intent/trial/trial-specs.md", "tests/trial.test.ts", "src/trial.ts"]) assert.ok(grep.includes(path), path);
    assert.match(text(check), /the requirement, the tests that cite it, and the code that cites it/);
    assert.match(text(check), /reviewer/);
  });

  // @spec ONB-SITE-055
  it("keeps the verification claim bounded", () => {
    const claim = text(section("check"));
    assert.match(claim, /mechanical/);
    assert.match(claim, /CI/);
    assert.match(claim, /does what the requirement says takes the test, or somebody reading the two together/);
    assert.match(claim, /what you mean/);
    assert.match(claim, /No search finds what nobody has written down/);
    assert.doesNotMatch(claim, /just a walk/);
  });

  // @spec ONB-SITE-038, ONB-SITE-042, ONB-SITE-043, ONB-SITE-061
  it("scales one feature's links up to the whole codebase", () => {
    const check = section("check");
    const dag = check.match(/<svg class="dag"[\s\S]*?<\/svg>/);
    assert.ok(dag, "the check section has the DAG");
    const edges = [...dag[0].matchAll(/<path class="dag-edge[^"]*"[^>]*>/g)].map((m) => m[0]);
    assert.ok(edges.length > 10);
    for (const edge of edges) assert.match(edge, /marker-end="url\(#dag-/);
    assert.ok(edges.filter((edge) => edge.includes("dag-edge-cross")).length >= 2);
    assert.match(text(check.match(/<figcaption>[\s\S]*?<\/figcaption>/)[0]), /Orange edges show a requirement reaching every file that needs it/);
    assert.match(text(check), /what LID calls an arrow/);
  });

  // @spec ONB-SITE-046, ONB-SITE-057, ONB-SITE-062, ONB-SITE-063, ONB-SITE-070
  it("says where your time goes, and the price", () => {
    const time = text(section("time"));
    assert.match(section("time"), /<h2[^>]*>Your time goes into the design\.<\/h2>/);
    assert.match(time, /HLD/);
    assert.match(time, /bug fix/);
    assert.match(time, /drifted from the design/);
    assert.match(time, /editable/);
    assert.match(time, /audit/);
    assert.match(time, /The price/);
    assert.match(time, /answer the agent's questions/);
    assert.match(time, /tokens/);
  });

  // @spec ONB-SITE-069
  it("keeps the one first-person sentence beside the price", () => {
    const time = section("time");
    const receipt = time.match(/<p>[^<]*\bI\b[\s\S]*?<\/p>/)[0];
    assert.ok(receipt.includes('href="/examples/"'), "the receipt links to the Examples page");
    assert.match(text(receipt), /intent trees/);
    assert.match(text(receipt), /aren't mine/);
    assert.doesNotMatch(text(receipt), /largest|63k/);
    const firstPerson = (page) => text(page.match(/<main[\s\S]*<\/main>/)[0]).split(/(?<=[.!?])\s+/).filter((s) => /\bI\b/.test(s)).length;
    assert.equal(firstPerson(html.Home), 1);
    // The Start page's path headings ("I'm evaluating.") are the reader's voice, which the design doc allows.
    for (const name of ["Examples", "Anti-patterns"]) assert.equal(firstPerson(html[name]), 0, name);
  });

  // @spec ONB-SITE-022
  it("asks for nothing beyond install and use", () => {
    for (const page of Object.values(html)) {
      const main = page.match(/<main[\s\S]*<\/main>/)[0];
      assert.doesNotMatch(main, /<form|newsletter|subscribe|sign up for/i);
      for (const m of main.matchAll(/class="btn btn-go"[^>]*href="([^"]+)"/g)) assert.match(m[1], /#quickstart$/);
    }
  });

  // @spec ONB-SITE-050
  it("surfaces the experimental plugin as opt-in, outside the core install", () => {
    const experimental = section("experimental");
    assert.match(experimental, /lid-experimental/);
    assert.match(experimental, /\/plugin install lid-experimental@jszmajda-lid/);
    assert.match(experimental, /plugins\/lid-experimental\/README\.md/);
    assert.doesNotMatch(section("quickstart"), /lid-experimental/);
  });

  // @spec ONB-SITE-068
  it("states a claim in each persuasive heading", () => {
    const h2 = (id) => text(section(id).match(/<h2[^>]*>([\s\S]*?)<\/h2>/)[1]);
    assert.equal(h2("gap"), "A short request leaves the decisions to your agent.");
    assert.equal(h2("narrowing"), "Each level you write down rules out what you didn't mean.");
    assert.equal(h2("change"), "Change your mind in one place, and the agent carries it down.");
    assert.equal(h2("check"), "One search finds everything built from a line.");
    assert.equal(h2("time"), "Your time goes into the design.");
    assert.equal(h2("teams"), "Alignment is a pull request.");
  });

  // @spec ONB-SITE-006, ONB-SITE-008, ONB-SITE-040, ONB-SITE-004
  it("keeps the Quickstart in step with the README", () => {
    const readme = readFileSync(join(siteDir, "..", "README.md"), "utf8");
    const commands = [...section("quickstart").matchAll(/<code>(\/[^<]+)<\/code>/g)].map((m) => m[1]);
    assert.equal(commands.length, 4);
    for (const command of commands) assert.ok(readme.includes(command), command);
    assert.match(section("hero"), /href="#quickstart"/);
  });
});

describe("repository README", () => {
  // @spec ONB-SITE-059, ONB-SITE-148
  it("says what LID is for before it explains what the links pay", () => {
    const readme = readFileSync(join(siteDir, "..", "README.md"), "utf8");
    const purpose = readme.match(/^## What LID Is For\n([\s\S]*?)^## /m);
    assert.ok(purpose, "the README has a section on what LID is for");
    assert.match(purpose[1], /what you meant, including what you hadn't thought to say/);
    for (const part of ["Draw intent out", "Keep it true", "See it realized"]) assert.ok(purpose[1].includes(`**${part}.**`), part);
    assert.match(purpose[1], /No check can show that everything you meant has been written down/);
    const start = readme.indexOf(purpose[0]);
    for (const payoff of ["**navigation**", "**attestation**"]) assert.ok(readme.indexOf(payoff) > start, payoff);
  });
});

// Each test here pins a decision another node owns that the site relies on, as the `## Relies on`
// section of marketing-site-design.md lists it. It reads the decision from its owner and checks that
// the site still agrees, so a change at the owner that the site has not taken up fails here.
describe("decisions other nodes own", () => {
  const repoRoot = join(siteDir, "..");
  const readme = () => readFileSync(join(repoRoot, "README.md"), "utf8");

  // Relies on the skills each plugin ships, invoked by their own names (`linked-intent-dev` § Plugin
  // Structure): every skill command the Quickstart and the Start page give, anywhere in their text,
  // names one of them.
  // @spec ONB-SITE-006, ONB-SITE-011, ONB-SITE-052
  it("names each skill by the name its plugin ships it under", () => {
    const shipped = {};
    for (const plugin of readdirSync(join(repoRoot, "plugins"))) {
      const skills = join(repoRoot, "plugins", plugin, "skills");
      if (!existsSync(skills)) continue;
      for (const dir of readdirSync(skills)) {
        const file = join(skills, dir, "SKILL.md");
        if (!existsSync(file)) continue;
        const name = readFileSync(file, "utf8").match(/^name:\s*"?([^"\n]+?)"?\s*$/m)?.[1];
        // A skill is invoked as /<skill> or /<plugin>:<skill>, with the plugin's name from its manifest.
        const manifest = join(repoRoot, "plugins", plugin, ".claude-plugin", "plugin.json");
        const pluginName = existsSync(manifest) ? JSON.parse(readFileSync(manifest, "utf8")).name : plugin;
        if (name) (shipped[name] ??= []).push(pluginName);
      }
    }
    const pages = { Quickstart: section("quickstart"), "Start page": html.Start.match(/<main[\s\S]*<\/main>/)[0] };
    for (const [where, page] of Object.entries(pages)) {
      let named = 0;
      // A command is a slash and a name standing alone in the page's text, in any markup; paths and
      // addresses (jszmajda/lid, linked-intent.dev/tour, /path/to) are not commands.
      // Names are matched loosely (any case, underscores) so that a mistyped command is checked, not skipped.
      for (const [command, first, second] of text(page).matchAll(/(?<![\w./:@-])\/([A-Za-z0-9_-]+)(?::([A-Za-z0-9_-]+))?(?![\w\/-])/g)) {
        if (first === "plugin") continue; // /plugin is Claude Code's own command
        const [plugin, skill] = second ? [first, second] : [null, first];
        named += 1;
        assert.ok((shipped[skill] ?? []).some((p) => !plugin || p === plugin),
          `The ${where} (marketing-site) gives ${command}, but no plugin ships a skill by that name (linked-intent-dev § Plugin Structure)`);
      }
      assert.ok(named > 0, `the ${where} gives skill commands`);
    }
  });

  // Relies on the marketplace's name and the plugins it lists (`project-structure` § Plugin
  // marketplace manifests, PROJ-STRUCT-028, PROJ-STRUCT-029), read from .claude-plugin/marketplace.json.
  // @spec ONB-SITE-006, ONB-SITE-008
  it("installs plugins the marketplace manifest lists, from the marketplace it names", () => {
    const manifest = JSON.parse(readFileSync(join(repoRoot, ".claude-plugin/marketplace.json"), "utf8"));
    const listed = manifest.plugins.map((p) => p.name);
    const commands = [
      ...[...section("quickstart").matchAll(/<code>(\/plugin install [^<]+)<\/code>/g)].map((m) => ["Quickstart", m[1].trim()]),
      ...[...readme().matchAll(/\/plugin install [^\s`'"<>)\]]+/g)].map((m) => ["README", m[0]]),
    ];
    for (const where of ["Quickstart", "README"]) {
      assert.ok(commands.some(([w]) => w === where), `the ${where} gives install commands`);
    }
    // Every install command in the Quickstart's text is one the markup above read.
    assert.equal(commands.filter(([w]) => w === "Quickstart").length, [...text(section("quickstart")).matchAll(/\/plugin install /g)].length,
      "The Quickstart (marketing-site) gives an install command outside <code>, which this test can't read");
    for (const [where, command] of commands) {
      const [, plugin, marketplace] = command.match(/^\/plugin install ([^@\s]+)@(\S+)$/) ?? [];
      assert.equal(marketplace, manifest.name,
        `The ${where} (marketing-site) gives "${command}", but .claude-plugin/marketplace.json names the marketplace "${manifest.name}" (project-structure § Plugin marketplace manifests, PROJ-STRUCT-028)`);
      assert.ok(listed.includes(plugin),
        `The ${where} (marketing-site) gives "${command}", but .claude-plugin/marketplace.json lists ${listed.join(", ")} (project-structure § Plugin marketplace manifests, PROJ-STRUCT-029)`);
    }
  });

  // Relies on how the tour's files mark the Tour page's parts (`tour` § The tour page; ONB-TOUR-004,
  // ONB-TOUR-130 to ONB-TOUR-133). The markers are read from those spec lines, and the page must show the
  // steps and topics the files hold inside their regions, in order, each topic under the anchor it gives,
  // each step named in the sidebar by what it covers, and nothing the files mark as agent-only or keep
  // outside the regions.
  // @spec ONB-SITE-073, ONB-SITE-077, ONB-SITE-079, ONB-SITE-080
  it("renders the tour's steps and topics as the tour's files mark them", () => {
    const where = "The Tour page (marketing-site)";
    const specs = readFileSync(join(repoRoot, "docs/intent/onboarding/tour/tour-specs.md"), "utf8");
    const stated = (id) => {
      const line = specs.match(new RegExp(`^.*\\*\\*${id}\\*\\*.*$`, "m"));
      assert.ok(line, `the tour's specs have no ${id}, which ${where} relies on`);
      const statement = line[0].slice(line[0].indexOf(`**${id}**`));
      return [...statement.matchAll(/`([^`]+)`/g)].map((m) => m[1]).filter((code) => !code.endsWith(".md"));
    };
    const comments = (id) => stated(id).filter((code) => code.startsWith("<!--"));
    const [stepsOpen, stepsClose, topicsOpen, topicsClose] = comments("ONB-TOUR-130");
    const [agentOpen, agentClose] = comments("ONB-TOUR-131");
    const [anchorForm] = comments("ONB-TOUR-132");
    const [separator] = stated("ONB-TOUR-133");
    assert.ok(topicsClose && agentClose && anchorForm?.includes("name") && separator,
      "ONB-TOUR-130 to ONB-TOUR-133 no longer state the markers in a form this test can read");
    const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const between = (open, close) => new RegExp(`^${escape(open)}\\n([\\s\\S]*?)^${escape(close)}$`, "gm");
    const words = (s) => s.replace(/<[^>]+>/g, " ").replace(/&[a-z0-9#]+;/gi, " ").toLowerCase().match(/[a-z0-9]+/g)?.join(" ") ?? "";
    const references = join(repoRoot, "plugins/linked-intent-dev/skills/linked-intent-dev/references");
    const content = html.Tour.match(/<div class="tour-content">[\s\S]*<\/div>/)?.[0];
    assert.ok(content, "the Tour page has its content block");
    const page = words(content);

    const read = (file, open, close) => {
      const text = readFileSync(join(references, file), "utf8");
      const regions = [...text.matchAll(between(open, close))];
      assert.equal(regions.length, 1, `${file} holds one region between ${open} and ${close} (tour, ONB-TOUR-130)`);
      const region = regions[0][1];
      const agentOnly = [...region.matchAll(between(agentOpen, agentClose))].map((m) => m[1]);
      const kept = region.replace(between(agentOpen, agentClose), "");
      const sections = kept.split(/^## /m).slice(1).map((part) => {
        const [title, ...body] = part.split("\n");
        return { title: title.trim(), body: body.join("\n") };
      });
      const outside = text.replace(regions[0][0], "").match(/^## .*$/gm) ?? [];
      return { sections, agentOnly, outside };
    };

    const steps = read("tour.md", stepsOpen, stepsClose);
    const topics = read("tour-topics.md", topicsOpen, topicsClose);
    const headings = [...content.matchAll(/<h2 id="step-\d+-h">([\s\S]*?)<\/h2>/g)].map((m) => text(m[1]));
    assert.deepEqual(headings, steps.sections.map((s) => s.title),
      `${where} does not show the steps tour.md holds between ${stepsOpen} and ${stepsClose}, in order (tour, ONB-TOUR-130)`);
    const labels = [...html.Tour.matchAll(/<ol class="tour-toc-steps">([\s\S]*?)<\/ol>/g)].flatMap((m) =>
      [...m[1].matchAll(/<a href="#step-\d+">([\s\S]*?)<\/a>/g)].map((a) => text(a[1]).toLowerCase()));
    assert.deepEqual(labels, steps.sections.map((s) => s.title.slice(s.title.indexOf(separator) + 1).trim().toLowerCase()),
      `${where} does not name each step in its sidebar by what its heading says it covers (tour, ONB-TOUR-133)`);

    const anchor = new RegExp(`^${escape(anchorForm).replace("name", "([a-z0-9-]+)")}$`, "m");
    const shown = [...content.matchAll(/<section class="tour-topic" id="([^"]+)"[^>]*>\s*<h3[^>]*>([\s\S]*?)<\/h3>/g)].map((m) => [m[1], text(m[2])]);
    assert.deepEqual(shown, topics.sections.map((s) => [s.body.match(anchor)?.[1], s.title]),
      `${where} does not show the topics tour-topics.md holds, in order, each under the anchor it gives (tour, ONB-TOUR-130, ONB-TOUR-132)`);

    for (const { file, parts } of [{ file: "tour.md", parts: steps }, { file: "tour-topics.md", parts: topics }]) {
      for (const s of parts.sections) {
        // A control for the absence checks below: each section's first line of prose is found the same way.
        const prose = s.body.split("\n").find((l) => /^[A-Z]/.test(l));
        if (prose) assert.ok(page.includes(words(prose)), `${where} does not show "${prose}" from ${file}`);
      }
      for (const block of parts.agentOnly) {
        const longest = block.split("\n").reduce((a, b) => (words(b).length > words(a).length ? b : a), "");
        assert.ok(!page.includes(words(longest)),
          `${where} shows "${longest.trim()}", which ${file} marks as agent-only (tour, ONB-TOUR-131)`);
      }
      for (const heading of parts.outside) {
        assert.ok(!page.includes(words(heading)),
          `${where} shows "${heading}", which ${file} keeps outside its region (tour, ONB-TOUR-130)`);
      }
    }
  });

  // Relies on the showcase file and the canonical topic as EXTENSIONS.md states them (`extensions`
  // § The discovery convention, § EXTENSIONS.md; EXT-001, EXT-005).
  // @spec ONB-SITE-054
  it("links to EXTENSIONS.md and to the topic it names", () => {
    const file = join(repoRoot, "EXTENSIONS.md");
    assert.ok(existsSync(file), "The README and the home page's ecosystem section (marketing-site) link to EXTENSIONS.md at the repository root (extensions § EXTENSIONS.md, EXT-001), which is missing");
    const topics = [...new Set([...readFileSync(file, "utf8").matchAll(/https:\/\/github\.com\/topics\/([A-Za-z0-9-]+)/g)].map((m) => m[1]))];
    assert.equal(topics.length, 1, `EXTENSIONS.md names one canonical topic (extensions § The discovery convention, EXT-005); it names ${topics.length}`);
    const [topic] = topics;
    const topicUrl = `https://github.com/topics/${topic}`;
    const ecosystem = section("ecosystem");
    assert.ok(ecosystem.includes(`href="${topicUrl}"`) && ecosystem.includes(`<code>${topic}</code>`),
      `The home page's ecosystem section (marketing-site) must name and link the topic EXTENSIONS.md names, ${topic} (extensions § The discovery convention, EXT-005)`);
    assert.match(ecosystem, /href="[^"]*\/EXTENSIONS\.md"/, "The home page's ecosystem section (marketing-site) must link to EXTENSIONS.md (extensions § EXTENSIONS.md, EXT-001)");
    assert.ok(readme().includes(`](${topicUrl})`),
      `The README (marketing-site) must link the topic EXTENSIONS.md names, ${topicUrl} (extensions § The discovery convention, EXT-005)`);
    assert.match(readme(), /\]\(EXTENSIONS\.md\)/, "The README (marketing-site) must link to EXTENSIONS.md (extensions § EXTENSIONS.md, EXT-001)");
  });
});

describe("link previews", () => {
  const meta = (page, key) => {
    const m = page.match(new RegExp(`<meta (?:property|name)="${key}" content="([^"]*)"`));
    return m ? m[1].replace(/&amp;/g, "&").replace(/&#39;/g, "'").replace(/&quot;/g, '"') : null;
  };
  const urls = { Home: "/", Start: "/start/", Examples: "/examples/", "Anti-patterns": "/anti-patterns/", Tour: "/tour/" };

  // @spec ONB-SITE-135
  it("names the page and the site on every page", () => {
    for (const [name, page] of Object.entries(html)) {
      const title = page.match(/<title>([^<]*)<\/title>/)[1].replace(/&amp;/g, "&");
      assert.equal(meta(page, "og:title"), title, name);
      const desc = meta(page, "description");
      assert.ok(desc, name);
      assert.equal(meta(page, "og:description"), desc, name);
      assert.equal(meta(page, "og:site_name"), "Linked-Intent Development", name);
      assert.ok(meta(page, "og:type"), name);
    }
  });

  // @spec ONB-SITE-136
  it("gives every page its canonical address", () => {
    for (const [name, page] of Object.entries(html)) {
      const url = `https://linked-intent.dev${urls[name]}`;
      assert.ok(page.includes(`<link rel="canonical" href="${url}"`), name);
      assert.equal(meta(page, "og:url"), url, name);
    }
  });

  // @spec ONB-SITE-137, ONB-SITE-138
  it("gives every page a large picture, the default card where it names none", () => {
    for (const [name, page] of Object.entries(html)) {
      assert.equal(meta(page, "og:image"), "https://linked-intent.dev/assets/social-card.png", name);
      assert.ok(meta(page, "og:image:alt"), name);
      assert.equal(meta(page, "og:image:width"), "1200", name);
      assert.equal(meta(page, "og:image:height"), "630", name);
      assert.equal(meta(page, "twitter:card"), "summary_large_image", name);
    }
    const png = readFileSync(join(out, "assets/social-card.png"));
    assert.equal(png.subarray(1, 4).toString(), "PNG");
    assert.equal(png.readUInt32BE(16), 1200);
    assert.equal(png.readUInt32BE(20), 630);
  });

  // @spec ONB-SITE-139
  it("keeps the default card's source beside the brand files", () => {
    const source = readFileSync(join(siteDir, "brand", "social", "social-card.html"), "utf8");
    assert.match(source, /How do you know your agent built what you meant\?/);
    assert.match(source, /linked-intent\.dev/);
    assert.match(source, /class="rings-svg"/);
    assert.match(source, /<svg[^>]*wordmark|class="wordmark"/);
  });
});
