import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "3")

import pymupdf
import rapidocr_onnxruntime.utils as ru
import onnxruntime as ort

_IS = ort.InferenceSession


class _W:
    def __new__(cls, path, sess_options=None, providers=None, **kw):
        if sess_options is not None:
            sess_options.intra_op_num_threads = 3
            sess_options.inter_op_num_threads = 1
        return _IS(path, sess_options=sess_options, providers=providers, **kw)


ru.InferenceSession = _W

from rapidocr_onnxruntime import RapidOCR
from multiprocessing import Pool

PDF = r"C:/Users/smart/Desktop/自科论文/自然科学经典导引(第三版) (桑建平) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
OUT = r"C:/Users/smart/Desktop/自科论文/.extract/pages"
os.makedirs(OUT, exist_ok=True)
DPI = 160

_ocr = None


def get_ocr():
    global _ocr
    if _ocr is None:
        _ocr = RapidOCR()
    return _ocr


def work(i):
    out = os.path.join(OUT, f"{i:04d}.txt")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return i, "skip"
    try:
        d = pymupdf.open(PDF)
        pix = d[i].get_pixmap(dpi=DPI)
        img = os.path.join(OUT, f"{i:04d}.png")
        pix.save(img)
        d.close()
        res, _ = get_ocr()(img)
        lines = [t for _, t, _ in res] if res else []
        with open(out, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        # 注意: 不在此处删除 png, 宿主 hook 会拦截 os.remove 并导致 worker 崩溃
        return i, "ok"
    except Exception as e:
        return i, f"err {e}"


if __name__ == "__main__":
    n = pymupdf.open(PDF).page_count
    todo = [i for i in range(n)
            if not (os.path.exists(os.path.join(OUT, f"{i:04d}.txt"))
                    and os.path.getsize(os.path.join(OUT, f"{i:04d}.txt")) > 0)]
    print(f"todo {len(todo)} of {n}", flush=True)
    t0 = time.time()
    done = 0
    with Pool(5) as pool:
        for i, st in pool.imap_unordered(work, todo, chunksize=1):
            done += 1
            if done % 10 == 0 or st.startswith("err"):
                el = time.time() - t0
                print(f"{done}/{len(todo)} p={i} {st} {el:.0f}s eta={el/max(done,1)*(len(todo)-done):.0f}s", flush=True)
    print("ALL DONE", round(time.time() - t0), flush=True)
