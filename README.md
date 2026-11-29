# KMUTT ND69 — สรุปสิ่งที่เรียน

สรุปเนื้อหาที่เรียนในโครงการ **KMUTT Non-Degree 2026 (ND69)** ภาควิชาระบบควบคุมและเครื่องมือวัด มจธ. ตั้งแต่ Week 01–05 จัดทำเป็นงาน **Mini-Project #1**

## เขียนให้ใครอ่าน
**มือใหม่ที่ไม่เคยเรียนหลักสูตรนี้** — อ่านแล้วควรเข้าใจว่าแต่ละหลักสูตรเรียนอะไร ทำไมสำคัญ ต้องติดตั้งอะไร และเจอปัญหาอะไรบ่อย
ใช้ภาษาไทย ส่วนศัพท์เทคนิคคงเป็นภาษาอังกฤษเพื่อให้ค้นต่อได้ ศัพท์ที่ไม่คุ้นดูได้ใน [คำศัพท์](common/glossary.md)

## สารบัญ

| หลักสูตร | หัวข้อ | เริ่มอ่าน |
|---|---|---|
| **ND1** | นักพัฒนา Edge AI และ AIoT สมัยใหม่ — ESP32-S3, FreeRTOS, firmware ระดับผลิตภัณฑ์ | [nd1/](nd1/README.md) |
| **ND2** | นักพัฒนา GUI/HMI สำหรับ Mobile และ Edge — เว็บแอปคุยกับฮาร์ดแวร์ผ่าน Web Serial / Web Bluetooth | [nd2/](nd2/README.md) |
| **ND3** | นักพัฒนา AI และ Digital Twin เชิงอุตสาหกรรม — middleware แบบ ROS, warehouse simulation, digital twin | [nd3/](nd3/README.md) |
| ทุกหลักสูตร | Git, GitHub และ Markdown (Week 05) | [common/git-github-markdown.md](common/git-github-markdown.md) |
| ทุกหลักสูตร | คู่มือแก้ปัญหาพื้นฐาน (Shell, USB/Port, PATH, Doctor) | [common/troubleshooting.md](common/troubleshooting.md) |
| ทุกหลักสูตร | ตัวอย่าง `AGENTS.md` และ Prompt Template สำหรับ AI agent | [common/ai-agent-templates.md](common/ai-agent-templates.md) |
| ทุกหลักสูตร | **Mini-Project #2** — dataset เสียงคำสั่ง 5 คำ และท่าทาง IMU 5 ท่า | [mini-project-2/](mini-project-2/README.md) |

## วิธีอ่าน
- แต่ละบทมีโครงเดียวกัน: เรียนอะไร → ทำไมสำคัญ → แนวคิดหลัก (มีแผนภาพ) → ขั้นตอนลงมือ → ปัญหาที่พบบ่อย → คำศัพท์ → แหล่งอ้างอิง
- ด้านบนและล่างของทุกหน้ามีลิงก์ 🏠 หน้าหลัก / ⬅ ก่อนหน้า / ถัดไป ➡
- แผนภาพเขียนด้วย [Mermaid](https://mermaid.js.org/) ซึ่ง GitHub วาดให้อัตโนมัติ

## โครงสร้าง repository
```text
├── README.md          หน้านี้
├── common/            เนื้อหาที่ใช้ร่วมกัน: คำศัพท์, Git/GitHub/Markdown
├── nd1/               ND1 — Edge AI & AIoT
├── nd2/               ND2 — GUI/HMI
├── nd3/               ND3 — AI & Digital Twin
└── mini-project-2/    Mini-Project #2 — dataset เสียงและ IMU
```

## ที่มาและหมายเหตุ
- เนื้อหาเรียบเรียงจากบันทึกการเรียนของผู้เขียน และเอกสารของผู้สอน **ผศ.ดร.สันติ นุราช** ที่ [github.com/drsanti/kmutt-nd69](https://github.com/drsanti/kmutt-nd69) — repo นี้ **ลิงก์ไป** เอกสารต้นฉบับ ไม่ได้คัดลอกไฟล์หรือรูปของผู้สอนมา
- ใช้ AI ช่วยเรียบเรียงและจัดรูปแบบ (ผู้สอนอนุญาตให้ใช้ได้)
- หากพบข้อผิดพลาด เปิด [Issue](https://github.com/Taopoon/kmutt-nd69-learning-notes/issues) แจ้งได้
