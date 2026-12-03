"""Design review captures for cadence PR #70 (#view focus ring). Synthetic data only, 1440x900 @2x, IST.
TREE=<worktree> LABEL=<sha> OUT=<dir> python3 capture70.py   (run once on the #67 base 788774c, once on ed5bf05)"""
import os, sys, json
from pathlib import Path
sys.path.insert(0, "/workspace/design-review-63")
import capture63 as C            # reads TREE / LABEL / OUT from the environment
from playwright.sync_api import sync_playwright
import review_fixtures as fx

at = C.at
OUT = C.OUT; LABEL = C.LABEL
R = {"label": LABEL, "tree": str(C.TREE), "cases": {}, "errors": {}}

VIEW_JS = r"""() => {
  const v = document.getElementById('view'), a = document.activeElement;
  const cs = getComputedStyle(v);
  const ac = a ? getComputedStyle(a) : null;
  const r = v.getBoundingClientRect();
  return {
    active: a ? (a.id ? '#' + a.id : a.tagName + (a.getAttribute('data-act') ? '[' + a.getAttribute('data-act') + ']' : '')) : null,
    activeIsView: a === v, activeIsBody: a === document.body,
    viewClass: v.className, kbRing: v.classList.contains('kb-ring'),
    viewFocusVisible: v.matches(':focus-visible'), viewFocus: v.matches(':focus'),
    viewOutline: { style: cs.outlineStyle, width: cs.outlineWidth, color: cs.outlineColor, offset: cs.outlineOffset },
    viewRect: { x: r.x, y: r.y, w: r.width, h: r.height },
    activeOutline: ac && { style: ac.outlineStyle, width: ac.outlineWidth, color: ac.outlineColor, offset: ac.outlineOffset },
    activeFocusVisible: a && a.matches ? a.matches(':focus-visible') : null,
    scrollY: window.scrollY, innerH: window.innerHeight, docH: document.documentElement.scrollHeight
  };
}"""
RULES_JS = r"""() => {
  const out = [];
  for (const sh of document.styleSheets) {
    let rules; try { rules = sh.cssRules; } catch (e) { continue; }
    for (const r of rules) {
      if (!r.selectorText) continue;
      if (/#view|\.view\b/.test(r.selectorText)) out.push({sheet: (sh.href||'inline').split('/').pop(), sel: r.selectorText, css: r.style.cssText});
    }
  }
  const rs = getComputedStyle(document.documentElement);
  return { rules: out, leaf: rs.getPropertyValue('--leaf').trim() };
}"""
FOCUSRING_JS = r"""() => {
  const a = document.activeElement, cs = getComputedStyle(a);
  return { el: a.getAttribute('data-act') || a.id || a.tagName, focusVisible: a.matches(':focus-visible'),
           style: cs.outlineStyle, width: cs.outlineWidth, color: cs.outlineColor, offset: cs.outlineOffset };
}"""
HIDE_JS = """() => { const s = document.createElement('style'); s.id = 'iris-hide-review';
  s.textContent = '.today .sync-note [data-act="review"] { display: none !important; }'; document.head.appendChild(s); }"""

def shot(h, name): h.shot(name)
def case(name, scn, fn, when=at(2026, 11, 26, 14, 0)):
    pg = h_.start(scn, when)
    try:
        R["cases"][name] = {}
        fn(pg, R["cases"][name])
        R["errors"][name] = [e for e in h_.errors if "favicon" not in e and "404" not in e]
    finally:
        h_.stop()
    print("ok", name)

def kb_use(pg):
    h_.open_sheet()
    pg.focus('#review-root [data-act="use"]'); pg.keyboard.press("Enter")
    pg.wait_for_selector("#review-root .sheet", state="detached"); pg.wait_for_timeout(200)
def mouse_use(pg):
    pg.click('.today .sync-note [data-act="review"]')
    pg.wait_for_selector("#review-root .sheet"); pg.wait_for_timeout(300)
    pg.click('#review-root [data-act="use"]')
    pg.wait_for_selector("#review-root .sheet", state="detached"); pg.wait_for_timeout(200)
def kb_undo(pg):
    pg.wait_for_selector('#review-toast [data-act="undo"]')
    pg.focus('#review-toast [data-act="undo"]'); pg.keyboard.press("Enter")
    pg.wait_for_selector("#review-toast", state="hidden"); pg.wait_for_timeout(200)
def mouse_undo(pg):
    pg.wait_for_selector('#review-toast [data-act="undo"]')
    pg.click('#review-toast [data-act="undo"]')
    pg.wait_for_selector("#review-toast", state="hidden"); pg.wait_for_timeout(200)
def blank_point(pg):
    # a point inside #view that is not on any control (clicking it focuses #view, the nearest focusable ancestor)
    return pg.evaluate("""() => { const v = document.getElementById('view').getBoundingClientRect();
      const pts = [[v.x + v.width - 40, v.y + v.height - 40], [v.x + 24, v.y + v.height - 40], [v.x + v.width / 2, v.y + v.height - 24]];
      for (const [x, y] of pts) { const e = document.elementFromPoint(x, y);
        if (e && !e.closest('button, a, input, select, textarea, [tabindex]:not(#view)')) return {x, y, hit: e.id || e.className || e.tagName}; }
      return {x: v.x + v.width - 40, y: v.y + v.height - 40, hit: 'fallback'}; }""")

def main():
    global h_
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        h_ = C.H(p, b)

        def f_base(pg, m):               # pixel-compare frames: nothing focused, no ring anywhere
            m["rules"] = pg.evaluate(RULES_JS); m["tokens"] = pg.evaluate(C.TOKENS_JS)
            m["today_text"] = C.note_text(pg); m["view"] = pg.evaluate(VIEW_JS)
            h_.shot("01-today-note")
            h_.open_sheet(); m["sheet_text"] = C.sheet_text(pg); h_.shot("02-sheet-open-one-entry")
        case("base", fx.one_entry(), f_base)

        def f_kb(pg, m):                 # (1a) keyboard Undo, Review button hidden -> focus falls back to #view
            kb_use(pg)
            pg.evaluate(HIDE_JS); kb_undo(pg)
            m["after_undo"] = pg.evaluate(VIEW_JS); h_.shot("03-keyboard-undo-ring-on-view")
            pg.keyboard.press("Tab"); pg.wait_for_timeout(120)           # (3a) blur clears the ring
            m["after_tab_blur"] = pg.evaluate(VIEW_JS); m["after_tab_focus"] = pg.evaluate(FOCUSRING_JS)
            h_.shot("06-ring-cleared-on-blur")
        case("keyboard-undo-fallback", fx.one_entry(), f_kb)

        def f_mouse(pg, m):              # (1b) mouse-clicked Undo, fallback to #view; (3b) pointerdown on #view clears
            mouse_use(pg)
            pg.evaluate(HIDE_JS); mouse_undo(pg)
            m["after_undo"] = pg.evaluate(VIEW_JS); h_.shot("04-mouse-undo-ring-on-view")
            pt = blank_point(pg); m["blank_point"] = pt
            pg.mouse.click(pt["x"], pt["y"]); pg.wait_for_timeout(150)  # pointerdown on #view itself: no blur happens
            m["after_pointerdown_on_view"] = pg.evaluate(VIEW_JS); h_.shot("07-ring-cleared-on-pointerdown")
        case("mouse-undo-fallback", fx.one_entry(), f_mouse)

        def f_plain(pg, m):              # (2) a plain mouse click on #view: no ring
            m["before"] = pg.evaluate(VIEW_JS)
            pt = blank_point(pg); m["blank_point"] = pt
            pg.mouse.click(pt["x"], pt["y"]); pg.wait_for_timeout(150)
            m["after_click"] = pg.evaluate(VIEW_JS); h_.shot("05-plain-mouse-click-on-view-no-ring")
        case("plain-mouse-click", fx.one_entry(), f_plain)

        def f_ptr_other(pg, m):          # (3c) ring up (keyboard Undo), then pointerdown on the header, outside #view
            kb_use(pg); pg.evaluate(HIDE_JS); kb_undo(pg)
            m["ring_up"] = pg.evaluate(VIEW_JS)
            pg.mouse.click(700, 30); pg.wait_for_timeout(150)
            m["after_header_click"] = pg.evaluate(VIEW_JS)
        case("pointerdown-outside-view", fx.one_entry(), f_ptr_other)

        def f_review_ring(pg, m):        # (4a) Review button ring after keyboard Undo, button visible
            kb_use(pg); kb_undo(pg)
            m["kb_undo_visible_review"] = {"view": pg.evaluate(VIEW_JS), "ring": pg.evaluate(FOCUSRING_JS)}
            h_.shot("08-review-button-ring-after-keyboard-undo")
        case("review-button-ring", fx.one_entry(), f_review_ring)

        def f_review_mouse(pg, m):       # (4a') same with a mouse Undo (focus-visible heuristics; recorded, not a spec item)
            mouse_use(pg); mouse_undo(pg)
            m["mouse_undo_visible_review"] = {"view": pg.evaluate(VIEW_JS), "ring": pg.evaluate(FOCUSRING_JS)}
            h_.shot("08b-review-button-after-mouse-undo")
        case("review-button-mouse", fx.one_entry(), f_review_mouse)

        def f_choice(pg, m):             # (4b) row choice buttons keep the 2px leaf ring
            h_.open_sheet()
            pg.focus('#review-root [data-act="use"]'); pg.keyboard.press("Shift+Tab"); pg.keyboard.press("Tab"); pg.wait_for_timeout(120)
            m["choice_use"] = pg.evaluate(FOCUSRING_JS)
            h_.shot("09-row-choice-button-ring")
            pg.keyboard.press("Tab"); pg.wait_for_timeout(100); m["next_button"] = pg.evaluate(FOCUSRING_JS)
            m["view_during_sheet"] = pg.evaluate(VIEW_JS)
        case("choice-ring", fx.one_entry(), f_choice)

        def f_last_mouse(pg, m):         # last held row resolved with the mouse: note gone, focus falls back to #view
            mouse_use(pg)
            m["after_last_row_mouse"] = pg.evaluate(VIEW_JS); h_.shot("10-last-row-by-mouse-fallback")
        case("last-row-by-mouse", fx.one_entry(), f_last_mouse)

        def f_close_mouse(pg, m):        # closing the sheet with the mouse, Review button visible: unchanged path
            pg.click('.today .sync-note [data-act="review"]'); pg.wait_for_selector("#review-root .sheet"); pg.wait_for_timeout(300)
            pg.keyboard.press("Escape"); pg.wait_for_selector("#review-root .sheet", state="detached"); pg.wait_for_timeout(150)
            m["after_escape"] = {"view": pg.evaluate(VIEW_JS), "ring": pg.evaluate(FOCUSRING_JS)}
        case("close-sheet", fx.one_entry(), f_close_mouse)

        def f_mid(pg, m):                # day boundary: 23:58 -> 00:04 IST, then Undo falls back to #view
            h_.open_sheet(); m["header_before"] = pg.inner_text("#header-date")
            pg.clock.run_for(6 * 60 * 1000); h_.srv_clock(at(2026, 11, 27, 0, 4))
            pg.wait_for_function("() => document.getElementById('header-date').innerText.indexOf('27') >= 0"); pg.wait_for_timeout(200)
            pg.focus('#review-root [data-act="use"]'); pg.keyboard.press("Enter")
            pg.wait_for_selector("#review-root .sheet", state="detached"); pg.wait_for_timeout(200)
            pg.evaluate(HIDE_JS); kb_undo(pg)
            m["header_after"] = pg.inner_text("#header-date"); m["after_undo"] = pg.evaluate(VIEW_JS)
            h_.shot("11-day-boundary-midnight-ring")
        case("day-boundary", fx.one_entry(), f_mid, when=at(2026, 11, 26, 23, 58))

        def f_short(pg, m):              # a short window: does the ring still read when #view is taller than the screen?
            pg.set_viewport_size({"width": 1100, "height": 520}); pg.wait_for_timeout(250)
            kb_use(pg); pg.evaluate(HIDE_JS); kb_undo(pg)
            m["after_undo"] = pg.evaluate(VIEW_JS); h_.shot("12-short-window-ring-on-view")
        case("short-window", fx.one_entry(), f_short)

        b.close()
    json.dump(R, open(OUT.parent / f"results-70-{LABEL}.json", "w"), indent=1, ensure_ascii=False)
    print("DONE", LABEL, len(list(OUT.glob("*.png"))))

h_ = None
if __name__ == "__main__":
    main()
