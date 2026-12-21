# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:** Nguyễn Tuấn Đạt
- **Lớp:** CNTT3
- **Link repository:** 
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** 3.14.5

## Câu 1. Phân tích độ phức tạp thuật toán

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_yeu_cau | O(n) | Vì vòng lặp for duyệt tối đa n mã và mỗi lần chạy chỉ so sánh trực tiếp trong O(1) |
| dem_yeu_cau_trung | O(n^2) | Hai vòng lặp lồng nhau duyệt qua khoảng n*(n-1)/2 cặp phần tử nên thời gian tăng theo bình phương n |
| kiem_tra_tat_ca | O(n) | Vòng lặp duyệt tối đa n yêu cầu trong danh sách và mỗi lần kiểm tra trạng thái tốn O(1) |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x] them_yeu_cau
- [x] xoa_yeu_cau
- [x] hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] them_yeu_cau, xoa_yeu_cau xoá hết _lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [X] tong_chi_phi
- [X] la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
len(ma) == 1
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Trường hợp cơ sở chỉ kiểm tra len(ma) == 1, nên khi truyền chuỗi rỗng "" hoặc chuỗi chẵn đối xứng sau khi cắt hết và hàm vẫn chạy tiếp tới ma[0] != ma[-1] và gây lỗi truy cập ngoài chỉ số.