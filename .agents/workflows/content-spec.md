---
description: Chạy quy trình Spec-Driven để lên kế hoạch nội dung chuẩn Content Factory (tham chiếu Spec Kit)
---

# Quy trình tạo Content theo Chuẩn Spec-Driven (Content Pyramid)

Quy trình này áp dụng tư duy của GitHub `spec-kit` vào hệ thống Content Factory của Brain2. Thay vì để AI tự tạo nội dung (vibe writing), quy trình này ép buộc việc tạo ra **Đặc tả (Spec)** và **Kế hoạch (Plan)** trước khi **Triển khai (Implement)**.

## Bước 1: Khởi tạo Bộ Quy tắc (Constitution)
- Đọc file `~/.gemini/GEMINI.md` để lấy Voice DNA và các quy tắc chung của hệ thống Brain2.
- Kiểm tra các Niche Strategy đang có trong Knowledge Items (e.g., Tài chính, Kinh doanh, Sức khỏe).
- **Mục tiêu:** Định hình giọng văn và định hướng nội dung gốc.

## Bước 2: Tạo Đặc tả Nội dung (Specify)
- **Hành động:** Yêu cầu người dùng (USER) cung cấp một ý tưởng cốt lõi (Pillar Idea), Pain point, hoặc Niche.
- Search Vault (bắt buộc) tìm các thư mục `01-Atomic/Stories/`, `01-Atomic/Concepts/`, `01-Atomic/Insights/` liên quan.
- Xác định **Pillar Content**: Nó giải quyết vấn đề lớn gì? Cho ai?
- Điền các thông tin vào bản Đặc tả.

## Bước 3: Lập Kế hoạch Chi tiết (Plan)
- Dựa vào Đặc tả, lên bộ khung **P.I.S.T Framework** (Pain, Insight, Solution, Transformation).
- Chia cái Pillar Content này theo **Kim tự tháp nội dung (Content Pyramid)**:
  - Tầng 1 (Pillar): Chủ đề chính
  - Tầng 2 (Core Derivatives): 3-5 khía cạnh cắt nhỏ
  - Tầng 3 (Micro Content): 5-10 mẩu tin ngắn, Quote, Video ngắn
  - Tầng 4 (Engagement): Các câu hỏi thả thính tương tác
- Lưu kế hoạch này thành file trong thẻ nháp (Inbox).
- Yêu cầu USER duyệt kế hoạch này trước khi làm tiếp.

## Bước 4: Chia task (Tasks)
- Mở `task.md` và tạo các đầu mục công việc cụ thể cho từng hạng mục trong Kế hoạch. Thay đổi chế độ (mode) nếu cần thiết.

## Bước 5: Triển khai Kế hoạch (Implement)
- Tiến hành thực thi các task: Viết dứt điểm từng nội dung và định dạng chuẩn Markdown. Không tự ý sáng tác thêm (vibe writing), chỉ bám sát Kế hoạch và Nguồn (từ Vault).
- Hỗ trợ review chất lượng bài post (dựa trên Hook Score và Tone of Voice).
- Hoàn thiện và thông báo cho người dùng.
