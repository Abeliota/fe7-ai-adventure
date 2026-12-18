#!/usr/bin/env python3
"""Low-cost perception for the FE7 GBA screen.

Local OCR (RapidOCR / ONNX Runtime) turns the 240x160 frame into text lines.
Small classical-CV routines find the map cursor and classify common screens.
Everything is cached by screenshot SHA-1 so the same pixels are never OCR'd
twice. The module never reads or writes emulator memory.

Important: this is a *perception* helper. It does not choose moves, targets,
items, or story branches; the player (the model) makes those decisions.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "pylibs"))
import cv2  # type: ignore
import numpy as np  # type: ignore
from rapidocr_onnxruntime import RapidOCR  # type: ignore

CACHE_DIR = ROOT / "tools" / "cache" / "ocr"
_OCR = None

_REPLACEMENTS = {
    "lron sword": "Iron sword",
    "lron axe": "Iron axe",
    "lron lance": "Iron lance",
    "lron bow": "Iron bow",
    "lronsword": "Iron sword",
    "lronaxe": "Iron axe",
    "ltem": "Item",
    "Affin": "Atkn",
    "Ihave": "I have",
    "I'm carrying a couple of": "I'm carrying a couple of",
}

_TERRAIN = [
    "Plain", "Plains", "Forest", "Woods", "Mountain", "Peak", "Road", "Fort",
    "Gate", "Village", "House", "Shop", "Armory", "Vendor", "Arena", "River",
    "Lake", "Sea", "Cliff", "Bridge", "Sand", "Ruins", "Wall", "Floor",
]
_MENU_WORDS = {
    "Attack", "Item", "Wait", "Trade", "Talk", "Visit", "Shop", "Armory",
    "Rescue", "Drop", "Seize", "End", "Staff", "Dance", "Play", "Steal",
    "Shove", "Swap", "Equip", "Use", "Discard", "Status", "Options", "Save",
    "Quit", "Suspend", "Yes", "No", "Support", "Exchange", "List", "Map",
}


def sha1_bytes(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def sha1_file(path: str | Path) -> str:
    return sha1_bytes(Path(path).read_bytes())


def load_rgb(path: str | Path):
    """Return a 240x160 RGB numpy array (Pillow) and a BGR cv2 array."""
    from PIL import Image
    pil = Image.open(path).convert("RGB")
    rgb = np.array(pil)
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    return rgb, bgr


def clean_text(s: str) -> str:
    s = s.strip()
    for a, b in _REPLACEMENTS.items():
        s = s.replace(a, b)
    return s


def get_ocr():
    global _OCR
    if _OCR is None:
        _OCR = RapidOCR()
    return _OCR


def ocr_image(path: str | Path, force: bool = False) -> dict:
    """OCR a screenshot with a content-addressed cache. Returns {"sha1", "items"}."""
    path = Path(path)
    raw = path.read_bytes()
    digest = sha1_bytes(raw)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{digest}.json"
    if cache_path.exists() and not force:
        try:
            return json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            pass
    t0 = time.time()
    res, _ = get_ocr()(str(path))
    items = []
    for box, txt, score in (res or []):
        xs = [float(p[0]) for p in box]
        ys = [float(p[1]) for p in box]
        items.append({
            "text": clean_text(str(txt)),
            "raw_text": str(txt),
            "score": round(float(score), 4),
            "box": [[round(x, 1), round(y, 1)] for x, y in box],
            "x0": round(min(xs), 1), "y0": round(min(ys), 1),
            "x1": round(max(xs), 1), "y1": round(max(ys), 1),
            "cx": round((min(xs) + max(xs)) / 2, 1),
            "cy": round((min(ys) + max(ys)) / 2, 1),
        })
    items.sort(key=lambda z: (round(z["y0"] / 5), z["x0"]))
    out = {"sha1": digest, "items": items, "ocr_seconds": round(time.time() - t0, 3),
           "engine": "RapidOCR(onnxruntime) 1.4.4"}
    cache_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def _small_white_blobs(rgb):
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    mask = ((r >= 232) & (g >= 232) & (b >= 232)).astype(np.uint8)
    n, labels, stats, cent = cv2.connectedComponentsWithStats(mask, 4)
    blobs = []
    for i in range(1, n):
        x, y, w, h, a = [int(v) for v in stats[i]]
        if 2 <= a <= 16 and w <= 5 and h <= 5:
            blobs.append({"cx": float(cent[i][0]), "cy": float(cent[i][1]),
                          "x": x, "y": y, "w": w, "h": h, "a": a})
    return blobs


def detect_cursor(rgb) -> dict | None:
    """Find the animated four-corner map cursor.

    In the pulse animation, each bracket corner briefly appears as a tiny
    near-white 2x2 dot. Four such dots in a 11..26 x 9..24 rectangle are a
    remarkably specific signature. This only detects; it never guesses.
    """
    blobs = _small_white_blobs(rgb)
    cands = []
    for i, a in enumerate(blobs):
        for j in range(i + 1, len(blobs)):
            b2 = blobs[j]
            if abs(a["cy"] - b2["cy"]) > 1.5:
                continue
            dx = abs(a["cx"] - b2["cx"])
            if not (11 <= dx <= 26):
                continue
            top = sorted([a, b2], key=lambda z: z["cx"])
            for k, c in enumerate(blobs):
                if k in (i, j):
                    continue
                for l in range(k + 1, len(blobs)):
                    if l in (i, j):
                        continue
                    d = blobs[l]
                    if abs(c["cy"] - d["cy"]) > 1.5:
                        continue
                    dx2 = abs(c["cx"] - d["cx"])
                    if abs(dx2 - dx) > 1.5:
                        continue
                    bot = sorted([c, d], key=lambda z: z["cx"])
                    dy = (bot[0]["cy"] + bot[1]["cy"]) / 2 - top[0]["cy"]
                    if not (9 <= dy <= 24):
                        continue
                    if abs(bot[0]["cx"] - top[0]["cx"]) > 1.5 or abs(bot[1]["cx"] - top[1]["cx"]) > 1.5:
                        continue
                    cx = sum(z["cx"] for z in (a, b2, c, d)) / 4
                    cy = sum(z["cy"] for z in (a, b2, c, d)) / 4
                    if cy < 8 or cy > 154:
                        continue
                    area_pen = sum(abs(z["a"] - 4) for z in (a, b2, c, d))
                    if area_pen > 40:
                        continue
                    cands.append({
                        "cx": round(cx, 1), "cy": round(cy, 1),
                        "screen_tile_x": int(round((cx - 8) / 16)),
                        "screen_tile_y": int(round((cy - 8) / 16)),
                        "dx": round(dx, 1), "dy": round(dy, 1),
                        "area_penalty": area_pen,
                        "confidence": round(max(0.0, 1.0 - area_pen / 60.0), 2),
                    })
    cands.sort(key=lambda z: (z["area_penalty"], -z["confidence"]))
    if cands:
        return cands[0]

    # Edge fallback: near the left/right map boundary the D-pad cursor can be
    # partially clipped off-screen, so only one vertical pair of white corner
    # dots remains visible. The other corners do not exist in the frame.
    edge_cands = []
    for i, a in enumerate(blobs):
        for j in range(i + 1, len(blobs)):
            b2 = blobs[j]
            if abs(a["cx"] - b2["cx"]) > 1.5:
                continue
            dy = abs(a["cy"] - b2["cy"])
            if not (9 <= dy <= 24):
                continue
            x = (a["cx"] + b2["cx"]) / 2
            y = (a["cy"] + b2["cy"]) / 2
            if not (8 <= y <= 154):
                continue
            if x <= 38:
                cx, edge = x - 10.0, "left_clipped"
            elif x >= 202:
                cx, edge = x + 10.0, "right_clipped"
            else:
                continue
            area_pen = abs(a["a"] - 4) + abs(b2["a"] - 4) + abs(a["w"] - b2["w"]) + abs(a["h"] - b2["h"])
            if area_pen > 28:
                continue
            edge_cands.append({
                "cx": round(cx, 1), "cy": round(y, 1),
                "screen_tile_x": int(round((cx - 8) / 16)),
                "screen_tile_y": int(round((y - 8) / 16)),
                "dx": None, "dy": round(dy, 1),
                "area_penalty": area_pen,
                "confidence": round(max(0.25, 0.72 - area_pen / 80.0), 2),
                "edge": edge,
            })
    edge_cands.sort(key=lambda z: z["area_penalty"])
    return edge_cands[0] if edge_cands else None


def _contains(text: str, *words: str) -> bool:
    return any(w.lower() in text for w in words)


def _menu_options(items):
    out = []
    for it in items:
        t = it["text"].strip().rstrip(".,:;")
        if t in _MENU_WORDS:
            out.append(t)
    # Preserve order, unique
    return list(dict.fromkeys(out))


def _chapter_title(items):
    for it in items:
        t = it["text"]
        m = re.search(r"(Prologue|Chapter)\s*[\dIVXivx]*\s*[:：]\s*(.+)", t, re.I)
        if m:
            return t
    return None


def analyze_array(rgb, bgr=None, source: str | None = None) -> dict:
    if bgr is None:
        bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    # OCR works from the screenshot path; analyze_array is for in-memory use.
    raise NotImplementedError("use analyze_screenshot(path)")


def analyze_screenshot(path: str | Path) -> dict:
    path = Path(path)
    rgb, bgr = load_rgb(path)
    oc = ocr_image(path)
    items = oc["items"]
    joined = " ".join(it["text"] for it in items)
    low = joined.lower()
    compact = re.sub(r"[^a-z0-9]+", "", low)
    chapter_title = _chapter_title(items)
    cursor = detect_cursor(rgb)

    save_menu = ("save" in low and ("no data" in low or "playtime" in low))
    chapter_title_flag = chapter_title is not None and not save_menu
    phase_banner = ("ENEMY PHASE" in joined.upper() or "PLAYER PHASE" in joined.upper() or
                    compact.startswith("enemyp") or compact.startswith("playerp"))
    battle_animation = ("hit" in low and "dmg" in low and ("crt" in low or "crit" in low))
    inventory = any(re.match(r"^(vulnerary|iron (sword|axe|lanc|bow)|steel (sword|axe|lanc|bow)|javelin|hand axe|door key|chest key)\b", it["text"].strip(), re.I)
                    for it in items if it["y0"] < 85)
    battle_forecast = ("crit" in low and not battle_animation and not inventory and
                       ("hp" in low or "x2" in low or "bandit" in low or "brigand" in low
                        or "batta" in low or "iron axe" in low))
    main_menu = "new game" in low and len(items) <= 8
    level_up = ("level" in low and "up" in low) or ("gained" in low and "level" in low)
    map_hud = (_contains(low, "avo", "def,", "def.") or "seize" in low or
               re.search(r"hp\s*\d+\s*/\s*\d+", low) is not None or
               any(re.search(r"\b(objective|defeat|rout|survive|protect)\b", it["text"], re.I) for it in items))
    has_long_line = any(len(it["text"]) >= 12 and (it["x1"] - it["x0"]) >= 65 and it["y0"] > 20 for it in items)
    has_sentence = any(re.search(r"[.!?…]\s*$", it["text"]) and it["y0"] > 20 and len(it["text"]) >= 7 for it in items) and not inventory
    # Mid-typewriter battle/story quips can arrive without the final punctuation
    # and therefore look short on the first frame. Any sizeable lower text line
    # that isn't a known HUD/menu label is still a message.
    unknown_sentence = any(
        it["y0"] > 20 and (
            len(it["text"]) >= 8
            or (len(it["text"]) >= 4 and re.search(r"[.!?…]\s*$", it["text"]))
            or (len(it["text"]) >= 3 and re.search(r"[!?…]\s*$", it["text"]))
        )
        for it in items
    ) and not inventory and not battle_animation and not battle_forecast
    # A page that consists only of "..." may produce no text OCR at all. The
    # large pale-cream upper message window is then the reliable signal.
    imin = rgb.min(axis=2).astype(np.int16)
    imax = rgb.max(axis=2).astype(np.int16)
    cream = ((imin >= 228) & ((imax - imin) <= 22))
    cream_top = int(cream[20:110, :].sum())
    cream_bottom = int(cream[90:150, :].sum())
    cream_dialogue = cream_top >= 1800
    message_like = has_long_line or has_sentence or chapter_title_flag or unknown_sentence or cream_dialogue
    menu = _menu_options(items)
    terrain = None
    for it in items:
        t = it["text"].strip().strip(",")
        for name in _TERRAIN:
            if t == name or t.startswith(name) and it["y0"] > 110:
                terrain = name
                break
        if terrain:
            break
    objective = None
    for it in items:
        if re.search(r"\b(seize|defeat|rout|survive|protect|escape)\b", it["text"], re.I) and it["y0"] < 35:
            objective = it["text"]
            break
    hp = None
    m = re.search(r"hp\s*(\d+)\s*/\s*(\d+)", low)
    if m:
        hp = {"current": int(m.group(1)), "max": int(m.group(2))}
    if save_menu:
        screen_type = "save_menu"
    elif chapter_title_flag:
        screen_type = "chapter_title"
    elif phase_banner:
        screen_type = "phase_banner"
    elif battle_animation:
        screen_type = "battle_animation"
    elif battle_forecast:
        screen_type = "battle_forecast"
    elif level_up:
        screen_type = "level_up"
    elif inventory:
        screen_type = "inventory"
    elif main_menu:
        screen_type = "main_menu"
    elif "personal information" in low:
        screen_type = "character_setup"
    elif map_hud and not has_long_line:
        screen_type = "map"
    elif message_like:
        screen_type = "dialogue"
    elif map_hud or cursor:
        screen_type = "map"
    elif menu:
        screen_type = "menu"
    else:
        screen_type = "unknown"

    # The bracket cursor is only exposed for actual map-selection states. On
    # text/menu screens small bright decorative pixels can form accidental quads.
    if screen_type != "map":
        cursor = None

    flags = {
        "chapter_title": chapter_title_flag,
        "save_menu": save_menu,
        "phase_banner": phase_banner,
        "message_box": bool(message_like and not chapter_title_flag and screen_type not in ("inventory", "battle_animation", "battle_forecast", "main_menu", "phase_banner")),
        "battle_animation": battle_animation,
        "battle_forecast": battle_forecast,
        "inventory": inventory,
        "level_up": level_up,
        "map_hud": bool(map_hud),
        "menu": menu,
    }
    summary_text = " | ".join(it["text"] for it in items)
    return {
        "image": str(path),
        "sha1": oc["sha1"],
        "width": int(rgb.shape[1]), "height": int(rgb.shape[0]),
        "screen_type": screen_type,
        "flags": flags,
        "cursor": cursor,
        "chapter_title": chapter_title,
        "objective": objective,
        "terrain": terrain,
        "hp": hp,
        "menu_options": menu,
        "ocr_text": summary_text,
        "ocr_items": items,
        "ocr_seconds": oc.get("ocr_seconds"),
        "classifier": "heuristic-v1",
        "visual": {"cream_top": cream_top, "cream_bottom": cream_bottom},
    }


def brief(state: dict) -> dict:
    """Compact event-oriented view for the gameplay layer (no repeated OCR body)."""
    return {k: state.get(k) for k in (
        "screen_type", "flags", "cursor", "chapter_title", "objective", "terrain",
        "hp", "menu_options", "ocr_text", "sha1",
    )}


def diff_images(path_a: str | Path, path_b: str | Path) -> dict:
    a = cv2.imread(str(path_a), cv2.IMREAD_COLOR)
    b = cv2.imread(str(path_b), cv2.IMREAD_COLOR)
    if a is None or b is None:
        return {"error": "missing image"}
    if a.shape != b.shape:
        return {"changed": True, "mean_abs_diff": 255.0, "changed_pixels": int(a.size)}
    d = cv2.absdiff(a, b)
    g = d.max(axis=2)
    return {
        "changed": bool((g > 12).sum() > 20),
        "mean_abs_diff": round(float(d.mean()), 3),
        "changed_pixels": int((g > 12).sum()),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--full", action="store_true")
    args = ap.parse_args()
    st = analyze_screenshot(args.image)
    print(json.dumps(st if args.full else brief(st), ensure_ascii=False, indent=2))
