"""Builds the fonts Playlet uses for Tamil, Malayalam and Hindi (Devanagari) text.

Roku draws one glyph per character: it does not reorder or join letters. So every joined shape
gets its own private-use code here, and source/utils/IndicText.bs turns text into those codes.
Usage: build_indic_font.py <folder with NAME-WEIGHT.ttf> <playlet-lib/src> <json for the tests>
"""
import json, os, sys, unicodedata
import uharfbuzz as hb
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates

SRC, LIB, OUT = sys.argv[1:4]
PARTS = sys.argv[4:] or ["Regular", "Bold", "East"]   # so that the three fonts can be built side by side
ZWJ = 0x200D
def rng(a, b, skip=()): return [c for c in range(a, b + 1) if c not in skip]
SCRIPTS = {
    "deva": dict(block=0x900, H=0x94D, cons=rng(0x915, 0x939, (0x929, 0x931, 0x934)) + rng(0x958, 0x95F),
        medial=(0x930, 0x92F, 0x935),
        grid=["", "\u0941", "\u0942", "\u0943", "\u0947", "\u0948", "\u0945", "\u094D", "\u0902", "\u0901",
              "\u0947\u0902", "\u0948\u0902", "\u0941\u0902", "\u0942\u0902", "\u0942\u0901", "\u093F", "\u093F\u0902"],
        post=["\u093E", "\u0940", "\u094B", "\u094C", "\u0949", "\u093E\u0902", "\u0940\u0902", "\u094B\u0902",
              "\u094C\u0902", "\u093E\u0901", "\u0949\u0902"], pre={}),
    "tamil": dict(block=0xB80, H=0xBCD, cons=[0xB95,0xB99,0xB9A,0xB9C,0xB9E,0xB9F,0xBA3,0xBA4]+rng(0xBA8,0xBAA)+rng(0xBAE,0xBB9),
        medial=(), grid=["", "\u0BCD", "\u0BBF", "\u0BC0", "\u0BC1", "\u0BC2"], post=["\u0BBE"],
        pre={"\u0BC6": ("\u0BC6", ""), "\u0BC7": ("\u0BC7", ""), "\u0BC8": ("\u0BC8", ""), "\u0BCA": ("\u0BC6", "\u0BBE"),
             "\u0BCB": ("\u0BC7", "\u0BBE"), "\u0BCC": ("\u0BC6", "\u0BD7"), "\u0BC6\u0BBE": ("\u0BC6", "\u0BBE"),
             "\u0BC7\u0BBE": ("\u0BC7", "\u0BBE"), "\u0BC6\u0BD7": ("\u0BC6", "\u0BD7")}),
    "mal": dict(block=0xD00, H=0xD4D, cons=rng(0xD15, 0xD39, (0xD29,)), medial=(0xD30, 0xD2F, 0xD35, 0xD32),
        grid=["", "\u0D4D", "\u0D41", "\u0D42"], post=[chr(c) for c in (0xD3E,0xD3F,0xD40,0xD43,0xD57)],
        pre={"\u0D46": ("\u0D46", ""), "\u0D47": ("\u0D47", ""), "\u0D48": ("\u0D48", ""), "\u0D4A": ("\u0D46", "\u0D3E"),
             "\u0D4B": ("\u0D47", "\u0D3E"), "\u0D4C": ("\u0D46", "\u0D57"), "\u0D46\u0D3E": ("\u0D46", "\u0D3E"),
             "\u0D47\u0D3E": ("\u0D47", "\u0D3E"), "\u0D46\u0D57": ("\u0D46", "\u0D57")}),
}
def move(texts, by): return ["".join(chr(ord(ch) + by) for ch in t) for t in texts]
D = SCRIPTS["deva"]
SCRIPTS["gujr"] = dict(block=0xA80, H=0xACD, cons=rng(0xA95, 0xAB9, (0xAA9, 0xAB1, 0xAB4)), medial=(0xAB0, 0xAAF, 0xAB5),
    grid=move(D["grid"], 0x180), post=move(D["post"], 0x180), pre={})
SCRIPTS["guru"] = dict(block=0xA00, H=0xA4D, cons=rng(0xA15, 0xA39, (0xA29, 0xA31, 0xA34, 0xA37)) + [0xA59, 0xA5A, 0xA5B, 0xA5C, 0xA5E],
    medial=(), pre={}, grid=["", "\u0A41", "\u0A42", "\u0A47", "\u0A48", "\u0A4B", "\u0A4C", "\u0A4D", "\u0A02", "\u0A70", "\u0A71",
        "\u0A41\u0A70", "\u0A42\u0A70", "\u0A41\u0A71", "\u0A47\u0A02", "\u0A48\u0A02", "\u0A4B\u0A02", "\u0A4C\u0A02",
        "\u0A3F", "\u0A3F\u0A70", "\u0A3F\u0A71"],
    post=["\u0A3E", "\u0A40", "\u0A3E\u0A02", "\u0A40\u0A02"])
SCRIPTS["beng"] = dict(block=0x980, H=0x9CD, cons=rng(0x995, 0x9B9, (0x9A9, 0x9B1, 0x9B3, 0x9B4, 0x9B5)) + [0x9DC, 0x9DD, 0x9DF],
    medial=(0x9B0, 0x9AF, 0x9AC), grid=["", "\u09C1", "\u09C2", "\u09C3", "\u09CD", "\u0981", "\u09C1\u0981", "\u09BF", "\u09BF\u0981"],
    post=["\u09BE", "\u09C0", "\u09BE\u0981"],
    pre={"\u09C7": ("\u09C7", ""), "\u09C8": ("\u09C8", ""), "\u09CB": ("\u09C7", "\u09BE"), "\u09CC": ("\u09C7", "\u09D7"),
         "\u09C7\u09BE": ("\u09C7", "\u09BE"), "\u09C7\u09D7": ("\u09C7", "\u09D7")})
# Telugu and Kannada: the first consonant carries the vowel sign, the others go below or after it.
SCRIPTS["telu"] = dict(block=0xC00, H=0xC4D, cons=rng(0xC15, 0xC39, (0xC29, 0xC34)), medial=(), pre={}, below=True, base="\u0C17",
    grid=[""] + [chr(c) for c in rng(0xC3E, 0xC4D, (0xC45, 0xC49))], split={})
SCRIPTS["knda"] = dict(block=0xC80, H=0xCCD, cons=rng(0xC95, 0xCB9, (0xCA9, 0xCB1, 0xCB4)), medial=(), pre={}, below=True, base="\u0C97",
    grid=[""] + [chr(c) for c in (0xCBE, 0xCBF, 0xCC1, 0xCC2, 0xCC3, 0xCC4, 0xCC6, 0xCCA, 0xCCC, 0xCCD)],
    split={"\u0CC0": ("\u0CBF", "\u0CD5"), "\u0CC7": ("\u0CC6", "\u0CD5"), "\u0CC8": ("\u0CC6", "\u0CD6"), "\u0CCB": ("\u0CCA", "\u0CD5")})
# Hindi-like scripts: half forms, and an "r" that moves on top of the next consonant (Punjabi has none).
HALF = {"deva": 0x930, "gujr": 0xAB0, "guru": 0, "beng": 0x9B0}
# Every range is private, or belongs to scripts that this font does not draw.
START = {"telu": 0xA000, "knda": 0xA600, "guru": 0xAC00, "gujr": 0xB400, "beng": 0xC400}
END = {"mal": 0xF8FF, "telu": 0xA5FF, "knda": 0xABFF, "guru": 0xB3FF, "gujr": 0xC3FF, "beng": 0xD7A3}
def split(text, H): return [tuple(map(ord, w.split(chr(H)))) for w in text.split()]
# Joined letters in real use, where listing all possible ones would not fit.
PAIRS = {"guru": split("ਪ੍ਰ ਕ੍ਰ ਤ੍ਰ ਸ੍ਰ ਗ੍ਰ ਦ੍ਰ ਬ੍ਰ ਭ੍ਰ ਫ੍ਰ ਫ਼੍ਰ ਸ਼੍ਰ ਮ੍ਰ ਟ੍ਰ ਡ੍ਰ ਜ੍ਰ ਵ੍ਰ ਧ੍ਰ ਥ੍ਰ ਖ੍ਰ ਨ੍ਰ ਹ੍ਰ ਨ੍ਹ ਮ੍ਹ ਲ੍ਹ ਰ੍ਹ ੜ੍ਹ ਣ੍ਹ ਵ੍ਹ ਬ੍ਹ ਜ੍ਹ ਯ੍ਹ ਗ੍ਹ ਦ੍ਹ ਚ੍ਹ ਕ੍ਹ ਸ੍ਵ ਦ੍ਵ ਤ੍ਵ ਕ੍ਵ ਧ੍ਵ ਧ੍ਯ ਸ੍ਯ ਤ੍ਯ ਦ੍ਯ ਕ੍ਯ".replace("\u0A38\u0A3C", "\u0A36").replace("\u0A2B\u0A3C", "\u0A5E"), 0xA4D)}
TRIPLES = {"beng": split("ন্দ্র ন্ত্র স্ত্র ষ্ট্র ন্দ্য ন্ত্য ক্ষ্ম ক্ষ্য স্থ্য ন্ধ্য ন্ধ্র ন্ত্ব জ্জ্ব ত্ত্ব ম্প্র ম্ব্র ম্ভ্র স্ক্র স্প্র ঙ্ক্ষ ক্ট্র ন্ট্র ন্ড্র চ্ছ্ব চ্ছ্র ষ্ঠ্য ষ্ট্য ন্ন্য ম্প্য ণ্ড্য ক্ত্র ক্স্ট স্ট্য ল্ক্য দ্দ্য দ্ধ্য ন্দ্ব ষ্প্র ঙ্ঘ্য ঙ্ক্য", 0x9CD)}

def shaper(path):
    font = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
    def shape(text):
        """-> ([(glyph, x, y)], advance) with absolute positions."""
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"kern": False, "dist": False})
        x, out = 0, []
        for i, p in zip(buf.glyph_infos, buf.glyph_positions):
            name = font.glyph_to_string(i.codepoint)
            if name not in ("NullMark", "space", "uni200D", "uni200C", "zwj", "zwnj"): out.append((name, x + p.x_offset, p.y_offset))
            x += p.x_advance
        return out, x
    return shape
def cat(*units):
    x, out = 0, []
    for g, adv in units: out += [(n, a + x, b) for n, a, b in g]; x += adv
    return out, x
def same(a, b):  # ".alt" half forms only differ in how far the top line reaches
    n = lambda u: sorted((g.replace(".alt", ""), x, y) for g, x, y in u[0])
    return a[1] == b[1] and n(a) == n(b)
def s(cps, H): return chr(H).join(chr(c) for c in cps)

HALANT = {"deva": "uni094D", "gujr": "viramagujr", "guru": "halantguru", "beng": "uni09CD"}
def plan(shapes):
    """Decides the code of every joined shape once (from the regular weight); both weights share it."""
    code, units, data = 0xE000, {}, {}
    def add(script, text, cut=None):
        nonlocal code
        units[code] = (script, text, cut); code += 1; return code - 1
    for name, c in SCRIPTS.items():
        sh, H = shapes[name], c["H"]
        code = START.get(name, code); half = name in HALF; ra = chr(HALF.get(name, 0))
        cores = [(x,) for x in c["cons"]]
        def join(core): return sh(s(core, H) + chr(H) + (chr(ZWJ) if half else ""))
        def greedy(cps):
            parts, i = [], 0
            while i < len(cps):
                n = next(k for k in (3, 2, 1) if tuple(cps[i:i + k]) in known and len(cps[i:i + k]) == k)
                parts.append(tuple(cps[i:i + n])); i += n
            return cat(*[join(p) for p in parts[:-1]], sh(s(parts[-1], H)))
        known = set(cores)
        for a in c["cons"]:
            for b in c["cons"]:
                if a == HALF.get(name) or (name in PAIRS and (a, b) not in PAIRS[name]): continue
                if c.get("below") and (a, b) != (c["block"] + 0x15, c["block"] + 0x37) and (a, b) != (0xC9C, 0xC9E): continue   # only "ksha" is one letter
                if not same(sh(s((a, b), H)), greedy((a, b))): cores.append((a, b))
        known = set(cores)
        cores += [t for t in TRIPLES.get(name, []) if t[2] not in c["medial"] and t[:2] in known]
        for p in [x for x in cores if len(x) == 2 and x[1] not in c["medial"]]:
            for m in c["medial"]:
                if m != 0xD32 and (name not in TRIPLES or p + (m,) in TRIPLES[name]) and not same(sh(s(p + (m,), H)), greedy(p + (m,))): cores.append(p + (m,))
        extra = [(0xBB8, 0xBB0), (0xBB6, 0xBB0)] if name == "tamil" else []
        d = data[name] = dict(H=H, block=c["block"], nt=len(c["grid"]), cores={"_".join(map(str, k)): i for i, k in enumerate(cores)})
        d["alias"] = code; code += 0x80
        for off in range(0x80): units[d["alias"] + off] = (name, chr(c["block"] + off), "raw")
        d["grid"] = code
        for k in cores:
            for t in c["grid"]: add(name, s(k, H) + t)
        d["reph"] = d["join"] = d["rephMark"] = d["singles"] = 0; d["ra"] = HALF.get(name, 0)
        if half:
            d["reph"] = code   # single consonants only; joined ones get the separate mark
            d["singles"] = len(c["cons"])
            KA = chr(c["cons"][0]); R = ra + chr(H) if d["ra"] else ""
            if R:
                for k in cores[:len(c["cons"])]:
                    for t in c["grid"]: add(name, R + s(k, H) + t)
                d["rephMark"] = add(name, R + KA, KA)
            d["join"] = code
            for k in cores: add(name, s(k, H) + chr(H) + chr(ZWJ))
        # tail -> [code before, grid column, code after, code after when there is a reph, code before when joined, column when joined]
        tails = d["tails"] = {}
        key = lambda t: "_".join(str(ord(x)) for x in t)
        al = lambda ch: d["alias"] + ord(ch) - c["block"]
        for i, t in enumerate(c["grid"]): tails[key(t)] = [0, i, 0, 0, 0, i]
        if half:
            I = chr(c["block"] + 0x3F); i_sign = al(I)
            for t in c["grid"]:
                if t[:1] == I: tails[key(t)][4:] = [i_sign, c["grid"].index(t[1:])]
        for t in c.get("post", []):
            post = al(t) if len(t) == 1 else add(name, KA + t, KA)
            rp = add(name, R + KA + t, KA) if half and R and name != "beng" else post
            tails[key(t)] = [0, 0, post, rp, 0, 0]
        for t, (a, b) in c["pre"].items():
            rp = al(b) if b else 0
            tails[key(t)] = [al(a), 0, al(b) if b else 0, rp, al(a), 0]
        # Letters with a shape of their own when a sign follows (Gujarati "ja" with "aa")
        d["whole"] = {f"{cores.index((0xA9C,))}|{key(t)}": add(name, chr(0xA9C) + t) for t in c["post"]} if name == "gujr" else {}
        d["below"] = 0; d["subs"] = {}; d["subGrid"] = 0
        if c.get("below"):
            B = c["base"]; h = chr(H); d["below"] = code
            for x in c["cons"]: d["subs"][str(x)] = add(name, B + h + chr(x), B) - d["below"]
            for x in c["cons"]:
                for y in (c["block"] + 0x30, c["block"] + 0x2F, c["block"] + 0x35):
                    two = sh(B + h + chr(x) + h + chr(y))
                    if len(two[0]) == 2 or (x, y) == (0xC1F, 0xC30): d["subs"][f"{x}_{y}"] = add(name, B + h + chr(x) + h + chr(y), B) - d["below"]
            for t, (a, b) in c["split"].items(): tails[key(t)] = [0, c["grid"].index(a), al(b), al(b), 0, 0]
            if name == "telu":   # the place of the small letters depends on the letter and the sign above them
                n = len(d["subs"]); d["subGrid"] = 0x4400
                for i, k in enumerate(cores):
                    for j, t in enumerate(c["grid"]):
                        for sub, o in d["subs"].items():
                            text = s(k, H) + h + h.join(chr(int(q)) for q in sub.split("_"))
                            units[0x4400 + (i * len(c["grid"]) + j) * n + o] = (name, text + t, ("sub", s(k, H) + t, d["below"] + o))
            if name == "knda": d["ra"] = 0xCB0; d["rephMark"] = add(name, "\u0CB0" + h + B, B)
        d["shri"] = add(name, "\u0BB8\u0BCD\u0BB0\u0BC0") if name == "tamil" else 0
        # Consonants that keep a visible halant when joined: a short-i sign goes after them.
        d["open"] = {"_".join(map(str, k)): 1 for k in cores if any(g[0] == HALANT[name] for g in join(k)[0])} if half else {}
        print(name, "cores", len(cores), "codes", hex(d["alias"]), "-", hex(code))
        if code > END.get(name, 0xF8FF) + 1: sys.exit("does not fit")
    return units, data

LATIN = rng(0x20, 0x7E) + rng(0xA0, 0x24F) + rng(0x250, 0x36F) + rng(0x370, 0x52F) + rng(0x1D00, 0x1DBF) + rng(0x1E00, 0x1EFF) + rng(0x2010, 0x214F)
# Codes above 0xFFFF move to an unused range that IndicText.bs knows: emojis to 0x3400, bold and other fancy letters to 0x4000.
EMOJI, FANCY = rng(0x1F000, 0x1FAFF), rng(0x1D400, 0x1D7FF)
def add_plain(base, order, cmap, wanted, sources, step=1):
    """Copies characters as they are, each from the first font that has it. wanted: character -> code."""
    fonts = [TTFont(f"{SRC}/{n}.ttf") for n in sources]
    sets = [(n, f.getBestCmap(), f.getGlyphSet(), base["head"].unitsPerEm / f["head"].unitsPerEm) for n, f in zip(sources, fonts)]
    for ch, code in wanted.items():
        if code in cmap: continue
        for n, cm, gs, k in sets:
            if ch not in cm: continue
            name = f"{n}.{cm[ch]}"
            if name not in base["hmtx"].metrics:
                rec = DecomposingRecordingPen(gs); gs[cm[ch]].draw(rec); pen = TTGlyphPen(None)
                rec.replay(TransformPen(pen, (k, 0, 0, k, 0, 0)))
                g = pen.glyph(); g.coordinates = GlyphCoordinates([(round(x / step) * step, round(y / step) * step) for x, y in getattr(g, "coordinates", [])])   # a coarser grid keeps the file small
                base["glyf"].glyphs[name] = g; order.append(name); base["hmtx"].metrics[name] = (round(gs[cm[ch]].width * k), 0)
            cmap[code] = name; break
def add_symbols(base, order, cmap, emojis):
    have = base.getBestCmap()
    w = {c: c for c in rng(0x2000, 0x27BF) + rng(0x27F0, 0x27FF) + rng(0x2900, 0x297F) + rng(0x2B00, 0x2BFF) if c not in have}
    add_plain(base, order, cmap, w, ["emoji-500", "sym2-400", "sym-400", "math-400"], 4)
    if emojis:
        add_plain(base, order, cmap, {c: 0x3400 + c - 0x1F000 for c in EMOJI if not 0x1F3FB <= c <= 0x1F3FF}, ["emoji-500"], 4)
        add_plain(base, order, cmap, {c: 0x3400 + c - 0x1F000 for c in rng(0x1F100, 0x1F1FF)}, ["sym-400", "sym2-400"], 4)
    add_plain(base, order, cmap, {c: c for c in rng(0x3000, 0x303F)}, ["sc-500"])
    for c in FANCY:
        t = unicodedata.normalize("NFKD", chr(c))
        if ord(t[0]) in have: cmap[0x4000 + c - 0x1D400] = have[ord(t[0])]
    for c in rng(0xFF01, 0xFF5E): cmap[c] = have[c - 0xFEE0]
    cmap[0x2764] = cmap[0x2665]   # the red heart: a solid one, as in the emoji
    for c, like in ((0x2500, 0x2014), (0x2501, 0x2014), (0x2502, 0x7C), (0x2503, 0x7C), (0x2551, 0x2016)): cmap[c] = have[like]
def open_base(weight):
    base = TTFont(f"{SRC}/latin-{weight}.ttf")
    o = subset.Options(); o.layout_features = []; o.notdef_outline = True; o.hinting = False; o.glyph_names = True
    o.drop_tables += ["GSUB", "GPOS", "GDEF", "STAT", "kern", "MVAR", "HVAR", "avar"]
    sb = subset.Subsetter(o); sb.populate(unicodes=LATIN); sb.subset(base)
    # A character that is still missing shows nothing, not a box.
    nd = base.getGlyphOrder()[0]; base["glyf"].glyphs[nd] = TTGlyphPen(None).glyph(); base["hmtx"].metrics[nd] = (0, 0)
    return base
def finish(base, order, cmap, weight, path, fam="Playlet Indic"):
    glyf, hmtx = base["glyf"], base["hmtx"]
    base.setGlyphOrder(order); glyf.glyphOrder = order
    for n in order:
        g = glyf[n]; g.recalcBounds(glyf); hmtx.metrics[n] = (round(hmtx.metrics[n][0]), getattr(g, "xMin", 0) or 0)
    base["cmap"].tables = [t for t in base["cmap"].tables if t.format == 4]
    for t in base["cmap"].tables: t.cmap.update(cmap)
    base["maxp"].numGlyphs = len(order); base["post"].formatType = 3.0
    for r in list(base["name"].names):
        if r.nameID in (1, 16): r.string = fam
        elif r.nameID in (4, 6): r.string = fam.replace(" ", "") + str(weight)
        elif r.nameID in (3, 25): base["name"].names.remove(r)
    base.save(path); print(path, os.path.getsize(path) // 1024, "KB", len(order), "glyphs")
def build_east(path):
    base = open_base(400); order = list(base.getGlyphOrder()); cmap = {}
    for n in ("sc-500", "jp-500", "kr-500"):
        add_plain(base, order, cmap, {c: c for c in TTFont(f"{SRC}/{n}.ttf").getBestCmap() if c > 0x2FFF}, [n], 8)
    add_symbols(base, order, cmap, False); finish(base, order, cmap, 500, path, "Playlet East")
def build(weight, units, shapes, path):
    base = open_base(weight)
    fonts = {n: TTFont(f"{SRC}/{n}-{weight}.ttf") for n in SCRIPTS}
    sets = {n: f.getGlyphSet() for n, f in fonts.items()}; cmaps = {n: f.getBestCmap() for n, f in fonts.items()}
    glyf, hmtx = base["glyf"], base["hmtx"]
    cmap = {}; order = list(base.getGlyphOrder()); made = {}; done = {}; later = []
    def put(name, g, adv):
        glyf.glyphs[name] = g; order.append(name); hmtx.metrics[name] = (adv, 0)
    def part(script, g):
        n = f"{script}.{g}"
        if n not in made:
            made[n] = 1; rec = DecomposingRecordingPen(sets[script]); sets[script][g].draw(rec)
            pen = TTGlyphPen(None); rec.replay(pen); put(n, pen.glyph(), sets[script][g].width)
        return n
    for code, (script, text, cut) in units.items():
        if cut == "raw":
            g = cmaps[script].get(ord(text))
            if g is None: continue
            seq, adv = [(g, 0, 0)], round(sets[script][g].width)
        else:
            seq, adv = shapes[script](text)
            if isinstance(cut, tuple):
                bare, w = shapes[script](cut[1]); left = [q[0] for q in seq]; seq = list(seq); ok = True
                for q in bare:
                    m = next((z for z in seq if z[0] == q[0]), None)
                    if m: seq.remove(m)
                    else: ok = False
                if not ok or not seq: later.append((code, cut[2])); continue
                seq = [(n, x - w, y) for n, x, y in seq]; adv = max(0, adv - w)
            elif cut:   # keep only what follows the consonant
                bare, w = shapes[script](cut); seq = list(seq)
                seq.pop(next(i for i, q in enumerate(seq) if q[0] == bare[0][0])) if cut and bare[0] not in seq else seq.remove(bare[0]); seq = [(n, x - w, y) for n, x, y in seq]; adv -= w
        same_as = (script, tuple((g, round(x), round(y)) for g, x, y in seq), round(adv))
        if same_as in done: cmap[code] = done[same_as]; continue
        done[same_as] = f"u{code:04X}"
        pen = TTGlyphPen({part(script, g): None for g, _, _ in seq})
        for g, x, y in seq: pen.addComponent(part(script, g), (1, 0, 0, 1, round(x), round(y)))
        put(f"u{code:04X}", pen.glyph(), adv); cmap[code] = f"u{code:04X}"
    for code, other in later: cmap[code] = cmap[other]
    for n, f in fonts.items():   # plain letters, signs and digits, under their own codes too
        for off in range(0x80):
            cp = SCRIPTS[n]["block"] + off
            if cp in cmaps[n]: cmap[cp] = part(n, cmaps[n][cp])
    for a, b in ((0xFF5C, 0x7C), (0x2758, 0x7C), (0x200B, None), (0x200C, None), (0x200D, None), (0xFE0F, None)):
        if b is None:
            if "blank0" not in order: put("blank0", TTGlyphPen(None).glyph(), 0)
            cmap[a] = "blank0"
        else: cmap[a] = base.getBestCmap()[b]
    add_plain(base, order, cmap, {c: c for c in rng(0xE00, 0xE7F)}, [f"thai-{weight}"])
    if weight == 400: add_symbols(base, order, cmap, True)   # only here: the bold font would double their size
    finish(base, order, cmap, weight, path)

shapes = {w: {n: shaper(f"{SRC}/{n}-{w}.ttf") for n in SCRIPTS} for w in (400, 600)}
units, data = plan(shapes[400])
json.dump(data, open(OUT, "w"))
os.makedirs(f"{LIB}/fonts", exist_ok=True)
for w, n in ((400, "Regular"), (600, "Bold")):
    if n in PARTS: build(w, units, shapes[w], f"{LIB}/fonts/PlayletIndic-{n}.ttf")
if "East" in PARTS: build_east(f"{LIB}/fonts/PlayletEast-Regular.ttf")
if "Regular" not in PARTS: sys.exit()
json.dump(data, open(OUT, "w"))
lines = ["' Generated by tools/indic/build_indic_font.py. Do not edit.", "function GetIndicScript(block as integer) as dynamic"]
for i, (n, d) in enumerate(data.items()): lines += [f'    {"else " if i else ""}if block = {d["block"]}', f"        return GetIndicScript_{n}()"]
lines += ["    end if", "    return invalid", "end function", ""]
for n, d in data.items():
    lines += [f"function GetIndicScript_{n}() as object", "    return {"]
    for k, v in d.items():
        if isinstance(v, dict): lines.append(f'        "{k}": {{ ' + ", ".join(f'"{a}": {json.dumps(b)}' for a, b in v.items()) + " }")
        else: lines.append(f'        "{k}": {v}')
    lines += ["    }", "end function", ""]
open(f"{LIB}/source/utils/IndicTextData.bs", "w", newline="\n").write("\n".join(lines))
