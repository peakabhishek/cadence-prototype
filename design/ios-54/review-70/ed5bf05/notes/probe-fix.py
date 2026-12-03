import os, sys, json
os.environ.update(TREE="/workspace/cadence-r70-ed5bf05", LABEL="ed5bf05-fixprobe", OUT="/workspace/design-review-70/build-fixprobe")
sys.path.insert(0, "/workspace/design-review-70")
import capture70 as K
C = K.C; fx = K.fx
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    K.h_ = C.H(p, b)
    pg = K.h_.start(fx.one_entry(), K.at(2026, 11, 26, 14, 0))
    K.kb_use(pg); pg.evaluate(K.HIDE_JS); K.kb_undo(pg)
    # Proposed alternative, injected only here: same 2px var(--leaf) ring, drawn above the right-hand scene panel.
    pg.evaluate("""() => { const s = document.createElement('style'); s.textContent =
      '#view{position:relative}#view:focus-visible,#view.kb-ring{outline:none}' +
      '#view:focus-visible::after,#view.kb-ring::after{content:"";position:absolute;inset:0;border:2px solid var(--leaf);pointer-events:none;z-index:2}';
      document.head.appendChild(s); }""")
    pg.wait_for_timeout(200)
    K.h_.shot("fixprobe-ring-above-scene")
    print(json.dumps(pg.evaluate(K.VIEW_JS)["viewRect"]))
    K.h_.stop(); b.close()
