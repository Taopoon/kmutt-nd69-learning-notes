# Mini-Project #2 — Dataset (Data Collection)

[🏠 หน้าหลัก](../README.md)

ชุดข้อมูลสำหรับ **Mini-Project / Assignment #2 — Data Collection** ของโครงการ KMUTT Non-Degree 2026 (ND69) ใช้ร่วมกันทั้ง ND1, ND2 และ ND3
- 🎙️ **voice/** — เสียงคำสั่ง 5 คำ คำละ 30 ไฟล์ อัดผ่านไมโครโฟนคอมพิวเตอร์
- 📱 **imu/** — สัญญาณ IMU 6 แกนจากบอร์ด ws28p 5 ท่า ท่าละ 30 ไฟล์ (มีท่า "อยู่นิ่ง")

ข้อมูลนี้ใช้สำหรับ train และทดสอบโมเดล Edge AI ใน On-site Workshop ครั้งที่ 2

## สรุปจำนวนไฟล์

<!-- dataset-summary:begin -->
| voice | ไฟล์ | สถานะ |
|---|---:|---|
| `_silence_` | 0 | เสริม (ไม่บังคับ) |
| `_unknown_` | 0 | เสริม (ไม่บังคับ) |
| `backward` | 0 | ⬜ ขาดอีก 30 |
| `forward` | 0 | ⬜ ขาดอีก 30 |
| `left` | 0 | ⬜ ขาดอีก 30 |
| `right` | 0 | ⬜ ขาดอีก 30 |
| `stop` | 0 | ⬜ ขาดอีก 30 |

| imu | ไฟล์ | สถานะ |
|---|---:|---|
| `idle` | 0 | ⬜ ขาดอีก 30 |
| `lift` | 0 | ⬜ ขาดอีก 30 |
| `run` | 0 | ⬜ ขาดอีก 30 |
| `shake` | 0 | ⬜ ขาดอีก 30 |
| `walk` | 0 | ⬜ ขาดอีก 30 |
<!-- dataset-summary:end -->

ตารางนี้สร้างด้วย `python scripts/check_dataset.py --update-readme`

## โครงสร้าง

```text
mini-project-2/
├── voice/                      # .wav — 16 kHz, mono, 16-bit, ราว 1 วินาที
│   ├── forward/                # "เดินหน้า"
│   ├── backward/               # "ถอยหลัง"
│   ├── left/                   # "เลี้ยวซ้าย"
│   ├── right/                  # "เลี้ยวขวา"
│   ├── stop/                   # "หยุด"
│   ├── _silence_/              # (เสริม) เสียงแวดล้อมตอนไม่ได้พูด
│   └── _unknown_/              # (เสริม) คำอื่นที่ไม่ใช่คำสั่ง
├── imu/                        # .csv — 100 แถว × (t_s, ax, ay, az, gx, gy, gz) = 2 วินาทีที่ 50 Hz
│   ├── idle/                   # อยู่นิ่ง (บังคับ)
│   ├── shake/                  # เขย่า / สั่น
│   ├── lift/                   # ยกขึ้นลง
│   ├── walk/                   # ถือบอร์ดแล้วเดิน
│   └── run/                    # ถือบอร์ดแล้ววิ่ง
└── scripts/
    └── check_dataset.py        # ตรวจจำนวนไฟล์และรูปแบบไฟล์
```

- ชื่อโฟลเดอร์คือ label ใช้ภาษาอังกฤษตัวเล็กเพื่อให้ใช้กับทุก OS และเครื่องมือได้ ส่วนคำที่พูดจริงดูตามตารางด้านล่าง
- **ไม่ zip ไฟล์** ใส่เป็นไฟล์แยกในโฟลเดอร์ตามที่ผู้สอนแนะนำ

### คำและท่าที่ใช้

| label | voice: คำที่พูด | | label | imu: ท่าทาง |
|---|---|---|---|---|
| `forward` | เดินหน้า | | `idle` | ถือนิ่ง ๆ หรือวางบนโต๊ะ มือสั่นเล็กน้อยตามธรรมชาติ |
| `backward` | ถอยหลัง | | `shake` | เขย่าซ้าย–ขวาเร็ว ๆ |
| `left` | เลี้ยวซ้าย | | `lift` | ยกบอร์ดขึ้นตรง ๆ ราว 20 cm แล้ววางลง |
| `right` | เลี้ยวขวา | | `walk` | ถือบอร์ดแล้วเดิน แกว่งแขนตามปกติ |
| `stop` | หยุด | | `run` | ถือบอร์ดแล้ววิ่ง หรือแกว่งแขนเร็วแบบวิ่ง |

### ชื่อไฟล์

ใช้รูปแบบเดียวกับที่เครื่องมือ `robotos-kws` ของแล็บ week08 บันทึกให้

```text
<session>_<speaker>_<device>_<index>.wav   เช่น s01_taopoon_pc_0000.wav
<session>_<speaker>_<device>_<index>.csv   เช่น s01_taopoon_ws28p_0000.csv
```
- **session** `s01`, `s02`, … เปลี่ยนเมื่อเปลี่ยนห้อง วัน หรือท่านั่ง
- **speaker** คนพูดหรือคนทำท่า (ตัวอักษร ตัวเลข และ `-` เท่านั้น)
- **device** `pc` (ไมค์คอม) หรือ `ws28p` (บอร์ด)

## วิธีเก็บข้อมูล

### 🎙️ เสียง — ด้วยเครื่องมือแล็บ week08

`robotos-kws` มีช่องคำ (slot) ตายตัว 4 ช่องคือ `red` `green` `blue` `off` จึงอัดทีละคำลงช่องใดก็ได้ แล้วย้ายไฟล์มาไว้ในโฟลเดอร์ของคำนั้น

```bash
# พูดคำว่า "เดินหน้า" 30 ครั้ง (บันทึกลง dataset/red/)
robotos-kws collect-pc --speaker taopoon --session s01 --labels red --takes 30
# ย้ายมาไว้ในโฟลเดอร์ของคำ แล้วทำซ้ำกับคำอื่นอีก 4 คำ
mv dataset/red/*.wav <path>/kmutt-nd69-learning-notes/mini-project-2/voice/forward/
```
เครื่องมือตัดคลิปเหลือ 1.0 วินาทีที่ 16 kHz ให้อัตโนมัติ และทิ้ง take ที่เบาหรือดังเกินไปให้ด้วย

### 🎙️ เสียง — ด้วย Audacity / Ocean Audio (ทางเลือก)

1. ตั้งค่า **mono**, **16 kHz (16000 Hz)**, **16-bit** และตรวจว่าเลือกไมค์ถูกตัว
2. อัดพูดคำเดิมซ้ำ 30 ครั้ง เว้นช่วงระหว่างคำ
3. เลือกทีละคำให้มีช่วงเงียบหัวท้ายเล็กน้อย แล้ว Export / Save Selection ตั้งชื่อตามรูปแบบด้านบน

### 📱 IMU — ด้วยบอร์ด ws28p

```bash
robotos detect                       # หาบอร์ดและพอร์ต
robotos check-imu                    # ตรวจว่า IMU ส่งข้อมูล ~50 Hz
robotos-kws collect-imu --person taopoon --session s01 --takes 30
```
กด Enter → รอ **GO** → ทำท่าภายใน 2 วินาที ไฟล์จะถูกบันทึกใน `imu_dataset/<ท่า>/` แล้วย้ายมาไว้ใน `imu/<ท่า>/`
- เครื่องมือมีช่องท่าตายตัว 4 ช่อง (`idle` `shake` `circle` `lift`) ท่า `walk` และ `run` ให้อัดลงช่อง `circle` ทีละท่า แล้วย้ายไฟล์ไปโฟลเดอร์ของท่านั้น
- ระหว่างอัดให้ทำท่าแบบเป็นธรรมชาติ ไม่ต้องเกร็ง

## ตรวจก่อนส่ง

```bash
cd mini-project-2
python scripts/check_dataset.py --update-readme
git add -A && git commit -m "Add session s01" && git push
```
สคริปต์เช็คว่าคำและท่าละไม่น้อยกว่า 30 ไฟล์, มีท่า `idle`, ไฟล์เสียงเป็น 16 kHz mono 16-bit และไฟล์ IMU มี 100 แถวกับคอลัมน์ครบ

## ที่มา

- งาน Mini-Project #2 ตามที่ ผศ.ดร.สันติ นุราช สั่งในคาบ Online ของ ND1, ND2 (28 พ.ย. 2026) และ ND3 (29 พ.ย. 2026)
- เทียบเคียงกับ [README ของผู้สอน](https://github.com/drsanti/kmutt-nd69#-mini-project--assignment-2-week-09--การเก็บรวบรวมชุดข้อมูล-data-collection) และแล็บ week08 ([ND1](https://github.com/drsanti/kmutt-nd69/blob/main/nd1/docs/week08/labs/README.md) · [ND3](https://github.com/drsanti/kmutt-nd69/blob/main/nd3/docs/week08/labs/README.md))
