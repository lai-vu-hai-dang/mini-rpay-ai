# mini-rpay-ai

Dự án học tập mô phỏng **kiến trúc** của hệ thống AI receptionist `rpay-ai-platform`.

> ⚠️ Đây là **skeleton cố ý chưa hoàn chỉnh**. Các file hiện chỉ có docstring và `TODO`.
> Chưa có route, business logic, luồng SMS/Voice hay booking nào chạy được.

## Mục đích

- Học Python Backend (package, import, FastAPI, async) và AI Engineering (agent, tool calling, guard).
- Hiểu cách một layered monolith tách trách nhiệm giữa transport, nghiệp vụ và hệ thống bên ngoài.
- Tự viết code từng bước theo lộ trình trong [docs/learning-roadmap.md](docs/learning-roadmap.md).

## Quan hệ với kiến trúc RPay AI

Dự án giữ nguyên các ranh giới kiến trúc chính của RPay AI:

```
routes → channels → receptionist → integrations / state
```

- Đây là **bản chuyển thể đơn giản hóa** để học, **không phải** bản sao mã nguồn gốc.
- Không chuyển sang Clean Architecture, không có tầng Repository/Service/Controller chung chung, không dùng DI container.
- `app/main.py` là composition root, nơi duy nhất "nối dây" các tầng.

Chi tiết xem [docs/architecture.md](docs/architecture.md).

## Thư mục chính

| Thư mục | Trách nhiệm |
|---|---|
| `app/routes/` | Ranh giới transport: nhận HTTP webhook / WebSocket, chuyển cho channel. |
| `app/channels/sms/` | Điều phối luồng SMS: nhận tin, xử lý nền, gọi receptionist. |
| `app/channels/voice/` | Điều phối cuộc gọi: vòng đời cuộc gọi, media bridge, live session, delegation. |
| `app/receptionist/` | Workflow receptionist dùng chung cho SMS và Voice: agent, tools, booking, guard, tenant, prompt, template. |
| `app/integrations/` | Ranh giới với hệ thống bên ngoài (Telnyx, RICH POS). |
| `app/state/` | State trong bộ nhớ: calls, messages, offers, booking actions, outbox. |
| `app/workers/` | Tác vụ nền: gửi outbox, dọn state hết hạn. |
| `app/mocks/` | Bản giả của Telnyx, GPT-Live, Agent, RICH POS. |
| `tests/` | Test (sẽ viết dần). |
| `docs/` | Tài liệu kiến trúc và lộ trình học. |

## Không dùng API trả phí thật

- Không có kết nối thật tới Telnyx, OpenAI hay RICH POS.
- Mọi hệ thống bên ngoài sẽ được thay bằng fake trong `app/mocks/`.
- `.env.example` chỉ chứa giá trị giả. Không bao giờ commit `.env`.
- Không có database, migration, Redis, JWT hay OAuth.

## Quy trình học (learning-first)

1. Đọc docstring của module trước khi viết code.
2. Mỗi giai đoạn chỉ implement đúng các file thuộc giai đoạn đó.
3. Viết test nhỏ cho phần vừa làm.
4. Kiểm tra lại hướng phụ thuộc (dependency direction) sau mỗi bước.

## Chuẩn bị môi trường (khi bắt đầu Stage 1)

Dependencies được **khai báo** trong `pyproject.toml` nhưng **chưa cài**. Khi sẵn sàng:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install fastapi uvicorn pydantic pytest
```

Yêu cầu Python 3.12+.
