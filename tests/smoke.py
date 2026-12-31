"""Exercise the offline instrument without a web server."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=which("chromium") or which("google-chrome"))
    page = browser.new_page(viewport={"width": 900, "height": 830}, offline=True)
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf8")
    page.set_content(html.replace("<script>", """<script>
    window.pitches = [];
    const start = OscillatorNode.prototype.start;
    OscillatorNode.prototype.start = function(t) {
        pitches.push(this.frequency.value);
        start.call(this, t);
    };
    """))
    box = page.locator("svg").bounding_box()
    x, y = box["x"] + box["width"]/2, box["y"] + box["height"]/2
    page.mouse.move(x, y-20)
    page.mouse.down()
    page.mouse.move(x, y+20, steps=8)
    page.mouse.up()
    expect(page.locator("#steps button")).to_have_text(["1C major", "2C minor"])
    assert page.evaluate("pitches.filter((_,i)=>i%3===0).map(Math.round)") == [
        262, 330, 392, 262, 311, 392]
    page.click("text=Torus")
    expect(page.locator("[data-note]")).to_have_count(12)
    expect(page.locator("[data-chord]")).to_have_count(24)
    page.click("#run")
    expect(page.locator("#steps button").nth(1)).to_have_attribute("aria-current", "true")
    expect(page.locator("#run")).to_contain_text("Play path")
    page.click("#undo")
    expect(page.locator("#steps button")).to_have_count(1)
    page.click("#clear")
    expect(page.locator("#run")).to_be_disabled()
    expect(page.locator("#save")).to_be_disabled()
    page.click("#pen")
    page.select_option("#pick", "0")
    page.click("#append")
    page.select_option("#pick", "1")
    page.click("#append")
    page.click("#append")
    path = page.locator("polyline").get_attribute("points")
    page.fill("#title", "Evening study")
    page.fill("#tempo", "112")
    page.check("#loop")
    with page.expect_download() as download:
        page.click("#save")
    saved = download.value
    assert saved.suggested_filename == "Evening study.tonnetz.json"
    page = browser.new_page(viewport={"width": 900, "height": 830}, offline=True)
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.set_content(html)
    page.fill("#tempo", "70")
    page.uncheck("#loop")
    page.set_input_files("#file", saved.path())
    expect(page.locator("#steps button")).to_have_text(["1C major", "2C minor", "3C minor"])
    expect(page.locator("#title")).to_have_value("Evening study")
    expect(page.locator("#tempo")).to_have_value("112")
    expect(page.locator("#loop")).to_be_checked()
    expect(page.locator("polyline")).to_have_attribute("points", path)
    page.click("#undo")
    page.click("#undo")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.set_input_files("#file", saved.path())
    page.set_input_files("#file", {"name": "bad.json", "mimeType": "application/json",
                                   "buffer": b'{"format":"tonnetz-paths","version":1}'})
    expect(page.locator("#notice")).to_contain_text("unchanged")
    expect(page.locator("#steps button")).to_have_count(1)
    assert not errors, errors
    browser.close()
    print("Passed offline drawing, pitches, torus, playback, undo, clear and file round trip.")
