# BÀI LÀM PHA 2 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:** Nguyễn Tuấn Đạt
- **Lớp:** CNTT3
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** 

## Câu 6. Hủy yêu cầu hỗ trợ khỏi hàng đợi

> Chấm trực tiếp trên file `techcare/hang_doi.py` (phương thức `huy_yeu_cau`).

- [X] huy_yeu_cau

## Câu 7. Kiểm thử bằng pytest

> Hai hàm test chấm trực tiếp trên file `techcare/test_huy_yeu_cau.py`.

### Kết quả chạy `python -m pytest -q test_huy_yeu_cau.py`

```text
PS H:\techcare_starter_kit\starter-kit> python -m pytest -q techcare\test_huy_yeu_cau.py
>> 
..                                                                                                                                                                   [100%]
2 passed in 0.01s
PS H:\techcare_starter_kit\starter-kit>
```

## Câu 8. Kiểm chứng và phân tích

### a) Kết quả chạy `python kiem_chung.py`

```text
PS H:\techcare_starter_kit\starter-kit> python -u "h:\techcare_starter_kit\starter-kit\techcare\kiem_chung.py"
TH1. Hàng đợi rỗng, gọi huy_yeu_cau('TC001')
   huy_yeu_cau trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng đợi chỉ có TC001, hủy TC001
   huy_yeu_cau trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng TC001, TC002, TC003; hủy phần tử cuối rồi thêm TC004
   huy_yeu_cau trả True; to_list() = ['TC001', 'TC002']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm TC004: to_list() = ['TC001', 'TC002', 'TC004']; size() = 3; head is None: False; tail is None: False
TH4. Hàng TC001, TC002; gọi huy_yeu_cau('TC999') (không có trong hàng)
   huy_yeu_cau trả False; to_list() = ['TC001', 'TC002']; size() = 2; head is None: False; tail is None: False
PS H:\techcare_starter_kit\starter-kit> 
```

| Trường hợp | Đúng/Sai | Nếu Sai: giải thích nguyên nhân |
|---|---|---|
| TH1. Hàng đợi rỗng | Đúng | Không có lỗi |
| TH2. Hàng đợi chỉ có 1 phần tử và hủy phần tử đó | Đúng | Không có lỗi |
| TH3. Hủy phần tử cuối hàng rồi thêm phần tử mới | Đúng | Không có lỗi |
| TH4. Hủy mã không tồn tại | Đúng | Không có lỗi |

### b) Phân tích độ phức tạp của `huy_yeu_cau`

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm Node cần hủy | O(n) | Danh sách liên kết đơn không hỗ trợ truy cập chỉ số nên phải duyệt tuần tự tối đa n Node |
| Gỡ Node khỏi danh sách liên kết (đã biết Node đứng trước) | O(1) | Chỉ cần cập nhật lại vài con trỏ next (và head/tail nếu ở biên) |
| Tổng thể `huy_yeu_cau()` | O(n) | Bước duyệt tìm kiếm O(n) chi phối tổng thời gian thực thi |

Nếu sử dụng danh sách liên kết đôi thì độ phức tạp tổng thể có giảm không? Giải thích:

```text
Không giảm, vẫn là O(n) trong trường hợp xấu nhất vì vẫn phải duyệt tuần tự để tìm Node có mã ma (chỉ bước gỡ Node khi đã có tham chiếu trực tiếp mới giảm xuống O(1)).
```