# 🛠️ Setup Guide — Brain2 Starter Kit

## Yêu cầu

| Tool                                   | Bắt buộc? | Mô tả                                                   |
| -------------------------------------- | --------- | ------------------------------------------------------- |
| [Obsidian](https://obsidian.md)        | ✅         | Vault viewer — nơi lưu trữ notes (miễn phí)             |
| [Antigravity](https://antigravity.dev) | ✅         | AI Agent chính — giao tiếp, ghi chú, nghiên cứu qua đây |
| Git                                    | ✅         | Clone repo                                              |

> 💡 **Quan trọng:** Bạn sẽ tương tác với Brain2 **qua Antigravity** là chính, không cần mở Obsidian để ghi chú. Obsidian chỉ là vault viewer — nơi bạn xem lại notes khi cần. Mọi thao tác ghi, tìm, phân tích đều qua Antigravity.

---

## Bước 1: Clone repo

```bash
git clone https://github.com/ledinhtruyen/brain2-starter.git ~/brain2
```

Hoặc download ZIP từ GitHub → giải nén vào `~/brain2`.

## Bước 2: Mở Obsidian vault

1. Mở Obsidian
2. Nhấn **"Open folder as vault"**
3. Chọn folder: `~/brain2/vault`

## Bước 3: Cài MCP Servers cho Antigravity

MCP (Model Context Protocol) là cách Antigravity kết nối với các hệ thống bên ngoài. Bạn cần cài các MCP servers sau:

### 🔴 BẮT BUỘC: Obsidian MCP

Cho phép Antigravity **đọc, ghi, tìm kiếm** notes trong Obsidian vault.

```json
// Thêm vào file cấu hình MCP của Antigravity
{
  "obsidian": {
    "command": "npx",
    "args": ["-y", "obsidian-mcp"],
    "env": {
      "OBSIDIAN_VAULT_PATH": "~/brain2/vault"
    }
  }
}
```

> Sau khi cài, Antigravity có thể: tạo note, đọc note, search vault, list notes — tất cả qua chat.

### 🟡 KHUYÊN DÙNG: Các MCP bổ sung

| MCP Server    | Tác dụng                                   | Khi nào cài                   |
| ------------- | ------------------------------------------ | ----------------------------- |
| **Firecrawl** | Web scraping + search cho `/deep-research` | Khi muốn AI nghiên cứu online |
| **Exa**       | Academic search cho research sâu           | Khi cần tìm papers/nghiên cứu |
| **Context7**  | Tra cứu docs thư viện/framework            | Khi làm kỹ thuật              |
| **Memory**    | Knowledge graph bổ sung                    | Khi vault lớn, cần graph view |

## Bước 4: Copy AI Workflows vào Antigravity

```bash
# Copy workflows
mkdir -p ~/.agent/workflows
cp ~/brain2/workflows/*.md ~/.agent/workflows/

# Copy AI config
mkdir -p ~/.gemini
cp ~/brain2/ai-config/GEMINI.md ~/.gemini/GEMINI.md
```

> ✅ Sau bước này, bạn có thể dùng `/reflect`, `/deep-research`, `/brain-gym`... trực tiếp trong Antigravity.

## Bước 5: Cài Obsidian Plugins (tùy chọn)

Vào **Settings → Community Plugins → Turn on**

| Plugin        | Tại sao cần                                              |
| ------------- | -------------------------------------------------------- |
| **Templater** | Tạo note từ template nhanh (khi dùng Obsidian trực tiếp) |
| **Dataview**  | Query vault, tạo bảng tự động                            |

> 💡 Brain2 hoạt động tốt ngay cả KHÔNG có plugin. Plugins chỉ hữu ích khi bạn mở Obsidian trực tiếp.

## Bước 6: Test thử!

Mở Antigravity và nói:

```
/reflect Hôm nay mình nhận ra rằng việc ghi chú có cấu trúc giúp mình nhớ lâu hơn gấp 3 lần so với ghi chú tự do.
```

→ Nếu Antigravity tạo được 1 note trong `01-Atomic/Reflections/` → **Setup thành công!** 🎉

---

## Cách dùng Brain2 qua Antigravity (workflow chính)

### 📝 Ghi chú — Không cần mở Obsidian

```
/reflect [suy ngẫm bất kỳ]           → Antigravity tự tạo note qua Obsidian MCP
/story-bank [kể câu chuyện]          → Tự cấu trúc thành story atom
```

### 🔍 Tìm kiếm — Hỏi AI thay vì tự lục

```
"Mình đã ghi gì về Curiosity Gap?"    → Antigravity search vault, trả kết quả
"Tìm stories liên quan đến career"    → Search theo tags/keywords
```

### 🧠 Nghiên cứu — AI đào sâu + lưu vault

```
/deep-research [chủ đề]              → Nghiên cứu online + vault → tạo atomic notes
/brain-gym                           → Ôn luyện 3 notes, Active Recall
```

### 📊 Phân tích & Nâng cấp vault

```
"Quét toàn bộ vault, phân tích gaps"  → Antigravity scan MOCs + concepts → đề xuất
/keystone-scan                        → Gap analysis chuyên sâu
/spaced-usage [bài viết]              → Dùng tri thức cũ trong context mới
```

### ✍️ Viết content chất lượng cao (AI Content Factory)

```
"Viết bài về [topic], dùng stories    → Antigravity lấy stories từ vault
 và insights trong vault"             → Inject DIKW layers vào bài viết
                                      → Content có chiều sâu trí tuệ
```

---

## Bước tiếp theo

→ Chuyển sang [ONBOARDING.md](ONBOARDING.md) để bắt đầu 7-day onboarding! 🚀


--- THÊM TỪ CONTENT-FACTORY ---

# Hướng Dẫn Cài Đặt & Onboarding

## Bước 1: Cài đặt môi trường

### 1.1 Cài Antigravity Agent
Nếu chưa có, cài Antigravity Agent theo hướng dẫn tại [github.com/ledinhtruyen/antigravity-agent](https://github.com/ledinhtruyen/antigravity-agent)

### 1.2 Cài Obsidian
Tải miễn phí tại [obsidian.md](https://obsidian.md). Sau khi cài, tạo vault mới hoặc dùng vault hiện có.

---

## Bước 2: Chọn chế độ

### Chế độ A: Dùng ngay DNA Truyền LD

Phù hợp nếu bạn muốn:
- Thử nghiệm hệ thống ngay lập tức
- Học cách hệ thống hoạt động với dữ liệu thực
- Viết bài theo phong cách Truyền LD

**Làm gì:**
1. Copy toàn bộ thư mục `vault-sample/01-Atomic/Stories/` vào Obsidian vault của bạn
2. Bắt đầu dùng workflow `/content-post`
3. Hệ thống sẽ dùng DNA Truyền LD + stories Truyền LD

### Chế độ B: Tạo DNA riêng cho bạn

Phù hợp nếu bạn muốn:
- Viết bài với giọng riêng của mình
- Hướng đến đối tượng riêng
- Dùng câu chuyện thật từ cuộc đời mình

**Làm gì:**
1. Chạy workflow `/onboarding-persona`
2. Trả lời các câu hỏi Agent đưa ra (xưng hô, giọng điệu, đối tượng...)
3. Kể ít nhất 10 câu chuyện → `/story-bank`
4. Bắt đầu viết bài → `/content-post`

---

## Bước 3: Cấu hình DNA riêng (Chế độ B)

### 3.1 Voice DNA — Giọng nói riêng

Mở file `personas/_template/voice-dna.yaml` và điền:

```yaml
voice:
  pronouns:
    self: ""           # Ví dụ: "tui", "mình", "tôi"
    audience: ""       # Ví dụ: "anh em", "bạn", "mọi người"
    expert_after_intro: ""  # Ví dụ: "ổng/bả", "anh ấy"
    
  tone:
    primary: ""        # confident-direct | warm-friendly | motivational
    personality: ""    # Mô tả ngắn: "đàn anh nói thẳng"
    
  fillers:
    library: []        # Ví dụ: ["nha", "há há", "cơ mà"]
    
  parentheticals:
    library: []        # Ví dụ: ["(tin mình đi)", "(và đây mới hay)"]
```

### 3.2 Content Pillars — Trụ cột nội dung

Mở `personas/_template/pillars.yaml` và chọn 3-5 trụ cột:

```yaml
pillars:
  - name: ""           # Ví dụ: "Sức khoẻ & Dinh dưỡng"
    description: ""    # Mô tả ngắn
    topics: []         # Ví dụ: ["dinh dưỡng", "tập luyện", "giấc ngủ"]
```

### 3.3 Target Audience — Đối tượng

Mở `personas/_template/audience.yaml`:

```yaml
audience:
  age_range: ""        # Ví dụ: "25-40"
  income: ""           # Ví dụ: "15-50 triệu/tháng"
  pain_points: []      # Nỗi đau chính
  daily_reality: ""    # Hoàn cảnh hàng ngày
```

### 3.4 Authority Library — Chuyên gia

Mở `personas/_template/authorities.yaml` và thêm 5-10 chuyên gia uy tín trong ngành:

```yaml
authorities:
  - name: ""           # Tên đầy đủ
    credential: ""     # Credential ngắn gọn
    field: ""          # Lĩnh vực
```

---

## Bước 4: Xây kho stories (QUAN TRỌNG NHẤT)

Stories (câu chuyện thật) là nguyên liệu quý nhất. Bạn nên có ít nhất **10 stories** trước khi viết bài đầu tiên.

### Cách kể story cho AI:

Chạy `/story-bank` rồi kể thô, tự nhiên. Ví dụ:

> "Hồi 2019 tui đang làm ở công ty A, bị sếp chê trước mặt cả team. Lúc đó tui muốn bỏ việc luôn. Nhưng thay vì bỏ, tui quyết định im lặng, về nhà nghĩ lại và viết ra 3 điều cần cải thiện. 2 tháng sau tui được thăng chức..."

AI sẽ:
1. Phân tích: ai, khi nào, chủ đề gì
2. Cấu trúc thành 5 phần (Bối cảnh → Vấn đề → Bước ngoặt → Kết quả → Bài học)
3. Lưu vào vault, sẵn sàng inject vào bài

### 10 chủ đề gợi ý kể story:

1. **Tiền bạc đầu tiên** — Lần đầu kiếm tiền bằng sức mình
2. **Sai lầm tài chính** — Mất tiền vì quyết định sai
3. **Bỏ cuộc đúng lúc** — Dừng 1 thứ và cuộc đời tốt hơn
4. **Thất bại lớn nhất** — Cụ thể: mất gì, đau thế nào
5. **Người thay đổi cuộc đời** — Ai ảnh hưởng đến bạn nhất
6. **Thói quen thay đổi tất cả** — Routine nào giúp bạn thành công
7. **Cuốn sách/bài giảng mở nắp** — Đọc/nghe gì thay đổi tư duy
8. **Bị chê/phản đối mạnh** — Phản ứng thế nào, giờ nhìn lại sao
9. **Burnout** — Kiệt sức và hồi phục
10. **Khoảnh khắc "đúng đường"** — Biết mình đang đi đúng

---

## Bước 5: Viết bài đầu tiên

Chạy workflow `/content-post` và bài viết sẽ được sản xuất qua 7 bước:

1. **Ý tưởng** — Chọn chủ đề, góc nhìn
2. **Nghiên cứu** — Scan vault, tìm stories + data
3. **Hook** — Viết câu mở đầu hấp dẫn
4. **Dàn bài** — Outline 5 phần, 1500-1800 từ
5. **Viết** — Voice DNA + inject stories
6. **Kiểm tra** — Chấm điểm, check auto-fail
7. **Hoàn thiện** — Format, sẵn sàng đăng

---

## Bước 6: Cải tiến liên tục

- Thêm stories mỗi tuần (mục tiêu 3-5/tuần)
- Review bài đã viết → calibrate tiêu chuẩn
- Mở rộng Authority Library khi tìm được chuyên gia mới
- Cập nhật Pain-Points khi hiểu audience sâu hơn

---

## FAQ

**Q: Có cần biết lập trình không?**
A: Không. Bạn chỉ cần Antigravity Agent và Obsidian.

**Q: Mất bao lâu để có hệ thống hoạt động?**
A: 1-2 tuần nếu siêng kể stories. Kho stories QUAN TRỌNG nhất.

**Q: Có thể dùng cùng lúc DNA Truyền LD VÀ DNA riêng không?**
A: Có. Hệ thống hỗ trợ nhiều persona cùng lúc.

**Q: Stories có bị ai đọc được không?**
A: Stories lưu trong Obsidian vault trên MÁY CỦA BẠN. Không upload đi đâu cả.

