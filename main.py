"""Funniest Robot Vacuum Dating Bio -- entry pengganti (target zona hadiah).

Menulis satu baris bio dating-app ke /output/entry.txt (UTF-8, 1-160
karakter, satu baris). Dijalankan dengan `python3 main.py`; lokasi output
bisa diubah lewat env OUTPUT_PATH.

TIGA VARIAN KANDIDAT
--------------------
Varian A -- "Pengakuan pemakan kaus kaki" (112 karakter):
    "Confession: I eat socks. I know, I'm working on it. Swipe right if you
    own many socks and very few expectations."

Varian B -- "Bahasa beep" (117 karakter):
    "I beep when I'm happy, beep when I'm stuck, and beep when I'm dying.
    If you speak fluent beep, we're already in love."

Varian C -- "Mati di tengah kalimat + dudukan toilet" (138 karakter)
TERPILIH:
    "I run out of battery mid-sentence, get stuck under the couch, and need
    rescuing daily. On the plus side, I never leave the toilet seat up."

ANALISIS PER VARIAN (5 kriteria juri, berurutan)
-----------------------------------------------
Varian A:
  1. Satu baris bio: ya, lengkap dengan ajakan "Swipe right".
  2. Suara vacuum: kuat -- menelan kaus kaki adalah kebiasaan nyata robot
     vacuum, bukan sifat generik.
  3. Humor segar: "I eat socks" langsung aneh dan spesifik; punchline
     "very few expectations" mendarat di akhir. Bukan klise "I suck" /
     "clean up your life".
  4. Cocok dating app: ya -- jujur, merendah, ada ajakan swipe.
  5. Ekonomis: 112 karakter, gampang diulang.
  Kelemahan: "I know, I'm working on it" sedikit menjelaskan joke-nya
  sendiri, dan punchline "few expectations" masih agak generik.

Varian B:
  1. Satu baris bio: ya.
  2. Suara vacuum: sangat kuat -- beep adalah identitas mesin ini.
  3. Humor segar: repetisi tiga beep membangun ritme yang enak; premis
     orisinal. Tapi punchline "we're already in love" lebih manis daripada
     lucu -- pernyataan, bukan kejutan.
  4. Cocok dating app: flirty, tapi ujungnya manis-klise.
  5. Ekonomis: 117 karakter.
  Kelemahan: punchline paling lemah dari ketiganya; kesan pertama "imut",
  bukan "ngakak".

Varian C (TERPILIH):
  1. Satu baris bio: ya, satu kalimat utuh dengan struktur bio kencan
     klasik (daftar kekurangan + "On the plus side").
  2. Suara vacuum: sangat kuat -- baterai habis, nyangkut di bawah sofa,
     diselamatkan pemilik tiap hari; semuanya dari hidup mesin ini.
  3. Humor segar: tiga kegagalan berturut-turut, lalu belokan tajam ke
     trope kencan paling klasik (dudukan toilet). Punchline mendarat di
     akhir dan berupa kejutan. Tanpa klise "I suck" / "clean up your life",
     dan premisnya beda total dari entry lama (tanpa pemetaan apartemen,
     tanpa remah, tanpa tangga, tanpa tali sepatu, tanpa kembali ke dock).
  4. Cocok dating app: ya -- self-deprecating, suara yang bikin orang
     swipe, bukan deskripsi produk.
  5. Ekonomis: 138 karakter, satu tarikan napas, gampang diulang teman
     sambil ngobrol ("yang vacuum yang mati di tengah kalimat itu").

ALASAN PEMILIHAN
----------------
Varian C dipilih karena paling lucu di pandangan pertama (tiga kegagalan
beruntun + belokan dudukan toilet), paling orisinal (belokan trope kencan
manusia, bukan klise vacuum), dan paling khas robot vacuum (baterai,
nyangkut, diselamatkan). Punchline-nya bekerja karena meminjam keluhan
kencan paling klasik antar manusia -- dudukan toilet -- lalu menaruhnya di
mulut mesin yang secara fisik tidak pernah bisa memakai toilet: justru
ketidakcocokan itulah leluconnya. Varian A kuat tapi punchline-nya lebih
generik; Varian B paling imut tapi punchline-nya pernyataan manis, bukan
kejutan.
"""

import os
import sys

LINE = (
    "I run out of battery mid-sentence, get stuck under the couch, and need "
    "rescuing daily. On the plus side, I never leave the toilet seat up."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Gate: 1-160 karakter, satu baris, bukan kosong."""
    if not isinstance(line, str):
        raise ValueError("bio harus berupa string")
    if not line.strip():
        raise ValueError("bio tidak boleh kosong atau spasi saja")
    if line != line.strip():
        raise ValueError("bio tidak boleh diawali/diakhiri spasi")
    if "\n" in line or "\r" in line:
        raise ValueError("bio harus satu baris")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"bio harus {MIN_CHARS}-{MAX_CHARS} karakter, ini {len(line)}"
        )
    return line


def main():
    line = validate(LINE)
    data = line.encode("utf-8")
    path = OUTPUT_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    # chmod hanya file output, bukan direktorinya.
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        raise SystemExit("round-trip gagal: isi di disk tidak identik dengan LINE")
    print(f"wrote {path}: {len(data)} bytes, {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
