# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem tin nhắn | Không cần dữ liệu nhập | In Tin nhắn: Chào anh Hùng (hoặc nội dung hiện tại); nếu rỗng in (trống) | Không có bẫy riêng. |
| Gõ một từ | Chuỗi từ bàn phím | Chuẩn hóa khoảng trắng hai đầu, thêm từ vào cuối; in Tin nhắn: <nội dung> | Chuỗi rỗng, chỉ có khoảng trắng, có khoảng trắng ở giữa hoặc dài hơn 20 ký tự: Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự. Gõ hợp lệ sau hoàn tác sẽ xóa lịch sử làm lại. |
| Xóa từ cuối | Không cần dữ liệu nhập | Lấy từ cuối, ghi thao tác ("xóa", từ) vào ngăn xếp hoàn tác; in Đã xóa "<từ>". Tin nhắn: <nội dung> | Tin nhắn rỗng: Lỗi: Tin nhắn đang trống. |
| Hoàn tác | Không cần dữ liệu nhập | Lấy thao tác gần nhất ở ngăn xếp hoàn tác, đảo ngược tác động, chuyển thao tác sang ngăn xếp làm lại; in Đã hoàn tác (<loại> "<từ>"). Tin nhắn: <nội dung> | Không còn thao tác: Lỗi: Không có thao tác để hoàn tác. Hoàn tác thao tác xóa phải thêm từ trở lại cuối tin nhắn. |
| Làm lại | Không cần dữ liệu nhập | Lấy thao tác gần nhất ở ngăn xếp làm lại, thực hiện lại, chuyển về ngăn xếp hoàn tác; in Đã làm lại (<loại> "<từ>"). Tin nhắn: <nội dung> | Không còn thao tác: Lỗi: Không có thao tác để làm lại. Thao tác gõ/xóa mới làm rỗng ngăn xếp làm lại. |
| Thoát | Lựa chọn 6 | In Đã lưu bản nháp. Tạm biệt! và kết thúc chương trình | Lựa chọn khác 1 đến 6: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.; tiếp tục hiện menu. |

## 2. Luồng chương trình

1.Tạo Draft; trong CLI nạp sẵn ba từ Chào, anh, Hùng. Hai ngăn xếp hoàn tác và làm lại ban đầu rỗng
2.In menu, nhận lựa chọn. Nếu chọn 1, hiển thị nội dung hiện tại
3.Nếu chọn 2, nhận một chuỗi và gọi type_word. Hàm loại khoảng trắng ở hai đầu, kiểm tra chuỗi có đúng một từ và dài 1–20 ký tự. Hợp lệ thì thêm từ, đẩy ("gõ", từ) vào undo và xóa redo
4.Nếu chọn 3, gọi delete_word. Nếu tin nhắn có từ thì lấy từ cuối, đẩy ("xóa", từ) vào undo và xóa redo
5.Nếu chọn 4, lấy thao tác trên đỉnh undo. Với gõ, bỏ từ cuối; với xóa, thêm từ trở lại cuối. Đẩy chính thao tác đó sang redo
6.Nếu chọn 5, lấy thao tác trên đỉnh redo và thực hiện lại: gõ thì thêm từ, xóa thì bỏ từ cuối. Đẩy thao tác về undo
7.Nếu ngăn xếp tương ứng rỗng hoặc dữ liệu không hợp lệ, hàm nghiệp vụ phát sinh ValueError; CLI bắt lỗi, in Lỗi: ... và tiếp tục vòng lặp
8.Nếu chọn 6, in lời chào tạm biệt và kết thúc. Lựa chọn ngoài 1–6 in thông báo không hợp lệ rồi quay lại menu

Mã giả:
UNDO:
    nếu undo rỗng: báo lỗi
    thao_tac = undo.pop()
    nếu thao_tac là (gõ, từ): bỏ từ cuối khỏi tin nhắn
    nếu thao_tac là (xóa, từ): thêm từ vào cuối tin nhắn
    redo.push(thao_tac)

REDO:
    nếu redo rỗng: báo lỗi
    thao_tac = redo.pop()
    nếu thao_tac là (gõ, từ): thêm từ vào cuối tin nhắn
    nếu thao_tac là (xóa, từ): bỏ từ cuối khỏi tin nhắn
    undo.push(thao_tac)


## 3. Hai ngăn xếp sau từng thao tác
| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
|Ban đầu | Chào anh Hùng | [] | [] |
|Xem tin nhắn | Chào anh Hùng | [] | [] |
|Xóa từ cuối (Hùng) | Chào anh | [("xóa", "Hùng")] | [] |
|Gõ Lan | Chào anh Lan | [("xóa", "Hùng"), ("gõ", "Lan")] | [] |
|Hoàn tác gõ Lan | Chào anh | [("xóa", "Hùng")] | [("gõ", "Lan")] |

| Hoàn tác xóa Hùng | Chào anh Hùng | [] | [("gõ", "Lan"), ("xóa", "Hùng")] |

## 4. Đỉnh ở cuối hay ở đầu list
Nên đặt đỉnh ngăn xếp ở cuối list khi đó push dùng append(value) và pop dùng pop(), cả hai đều có thời gian O(1) trung bình/khấu hao.Nếu đặt đỉnh ở đầu list, thêm phần tử bằng insert(0, value) và lấy bằng pop(0). Cả hai phải dịch chuyển các phần tử còn lại trong list nên có thời gian O(n). Vì vậy đặt đỉnh ở cuối giúp thao tác ngăn xếp hiệu quả hơn, đặc biệt khi lịch sử làm lại có nhiều thao tác
