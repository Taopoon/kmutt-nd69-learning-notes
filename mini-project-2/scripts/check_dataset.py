#!/usr/bin/env python3
"""ตรวจ dataset ของ Mini-Project #2 (KMUTT ND69) แล้วสรุปจำนวนไฟล์ต่อ label

ใช้แค่ standard library ไม่ต้องติดตั้งอะไรเพิ่ม

    python scripts/check_dataset.py                  # ตรวจแล้วพิมพ์ตารางสรุป
    python scripts/check_dataset.py --update-readme  # เขียนตารางสรุปลง README.md ด้วย

เกณฑ์ที่ตรวจ (ตามที่ผู้สอนสั่งในคลาส):
- voice: อย่างน้อย 5 คำ คำละอย่างน้อย 30 ไฟล์ .wav — 16 kHz, mono, 16-bit
  (โฟลเดอร์ที่ขึ้นต้นด้วย _ เช่น _silence_ / _unknown_ เป็นของเสริม ไม่นับเป็นคำ)
- imu: อย่างน้อย 5 ท่า ท่าละอย่างน้อย 30 ไฟล์ .csv ต้องมีท่า idle (อยู่นิ่ง)
  ไฟล์จาก `robotos-kws collect-imu` มี 100 แถว × คอลัมน์ t_s, ax, ay, az, gx, gy, gz
"""
import argparse
import csv
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_LABELS = 5
MIN_FILES = 30
IMU_COLUMNS = ["t_s", "ax", "ay", "az", "gx", "gy", "gz"]
IMU_ROWS = 100
BEGIN, END = "<!-- dataset-summary:begin -->", "<!-- dataset-summary:end -->"


def check_wav(path):
    try:
        with wave.open(str(path), "rb") as w:
            rate, ch, width, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
    except (wave.Error, EOFError) as e:
        return [f"อ่านไฟล์ไม่ได้ ({e})"]
    problems = []
    if rate != 16000:
        problems.append(f"sample rate {rate} Hz (ต้อง 16000)")
    if ch != 1:
        problems.append(f"{ch} channels (ต้อง mono)")
    if width != 2:
        problems.append(f"{width * 8}-bit (ต้อง 16-bit)")
    dur = n / rate if rate else 0
    if not 0.5 <= dur <= 2.0:
        problems.append(f"ยาว {dur:.2f} s (ควรราว 1 s)")
    return problems


def check_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows:
        return ["ไฟล์ว่าง"]
    header, body = [c.strip() for c in rows[0]], rows[1:]
    problems = []
    if header != IMU_COLUMNS:
        problems.append(f"คอลัมน์ {header} (ต้อง {IMU_COLUMNS})")
    if len(body) != IMU_ROWS:
        problems.append(f"{len(body)} แถว (ต้อง {IMU_ROWS})")
    return problems


def scan(kind, ext, checker):
    base = ROOT / kind
    labels = sorted(p for p in base.iterdir() if p.is_dir()) if base.exists() else []
    result = []
    for d in labels:
        files = sorted(d.glob(f"*{ext}"))
        bad = {f.name: pr for f in files if (pr := checker(f))}
        result.append((d.name, len(files), bad))
    return result


def evaluate(kind, result, required=()):
    main = [r for r in result if not r[0].startswith("_")]
    ok_labels = [r for r in main if r[1] >= MIN_FILES and not r[2]]
    errors = []
    if len(ok_labels) < MIN_LABELS:
        errors.append(f"{kind}: ผ่านเกณฑ์ {len(ok_labels)} label (ต้องอย่างน้อย {MIN_LABELS} label × {MIN_FILES} ไฟล์)")
    for req in required:
        if req not in [r[0] for r in ok_labels]:
            errors.append(f"{kind}: ต้องมี {req} อย่างน้อย {MIN_FILES} ไฟล์")
    return errors


def table(kind, result):
    lines = [f"| {kind} | ไฟล์ | สถานะ |", "|---|---:|---|"]
    for name, n, bad in result:
        extra = name.startswith("_")
        if bad:
            status = f"⚠️ ไฟล์มีปัญหา {len(bad)} ไฟล์"
        elif n >= MIN_FILES:
            status = "✅"
        elif extra:
            status = "เสริม (ไม่บังคับ)" if n == 0 else f"เสริม · {n} ไฟล์"
        else:
            status = f"⬜ ขาดอีก {MIN_FILES - n}"
        lines.append(f"| `{name}` | {n} | {status} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--update-readme", action="store_true", help="เขียนตารางสรุปลง README.md")
    args = ap.parse_args()

    voice = scan("voice", ".wav", check_wav)
    imu = scan("imu", ".csv", check_csv)
    errors = evaluate("voice", voice) + evaluate("imu", imu, required=("idle",))

    summary = table("voice", voice) + "\n\n" + table("imu", imu)
    print(summary + "\n")
    for kind, result in (("voice", voice), ("imu", imu)):
        for name, _, bad in result:
            for fname, pr in bad.items():
                print(f"  {kind}/{name}/{fname}: " + "; ".join(pr))
    print("\n".join(errors) if errors else "✅ ครบตามเกณฑ์ Mini-Project #2")

    if args.update_readme:
        readme = ROOT / "README.md"
        text = readme.read_text(encoding="utf-8")
        if BEGIN in text and END in text:
            head, rest = text.split(BEGIN, 1)
            _, tail = rest.split(END, 1)
            readme.write_text(f"{head}{BEGIN}\n{summary}\n{END}{tail}", encoding="utf-8")
            print("อัปเดตตารางใน README.md แล้ว")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
