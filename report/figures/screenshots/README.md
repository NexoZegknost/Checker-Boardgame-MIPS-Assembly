# Ảnh chụp màn hình cho báo cáo

Chép ảnh vào thư mục này, **đặt đúng tên file** như bảng dưới (đuôi `.png`, `.jpg` hoặc `.pdf` đều được).
Biên dịch lại báo cáo là ảnh tự thay vào khung "KHUNG CHỜ HÌNH ẢNH"; chưa có ảnh thì khung vẫn giữ nguyên.

## Chuẩn bị

1. Mở MARS, bật *Settings → Assemble all files in directory*, mở `src/main.asm`, bấm Assemble rồi Run.
2. Chụp vùng **Run I/O** (cửa sổ dưới cùng). Phóng to cỡ chữ một chút, cắt sát nội dung.
3. Ván đầu tiên bắt đầu ngay khi Run. Mỗi dòng trong cột "Gõ" là một lần gõ rồi Enter, **gõ ở lời nhắc `Enter starting square:`**. Gõ `m` ở đó để mở menu.
4. **Cài đặt trong Settings được giữ lại giữa các ván cho tới khi bấm Reset.** Trước mỗi hình, bấm Reset rồi Run lại để về mặc định; nếu không, hình sau sẽ dính cài đặt của hình trước (ví dụ đang ở kiểu nhập chọn từ danh sách thì gõ `21` `17` không chạy).

## 19 hình

| Tên file | Hình trong báo cáo | Gõ lần lượt | Chụp phần nào |
|---|---|---|---|
| `01-ban-co-dau-van` | Bàn cờ lúc bắt đầu và lời nhắc (ch. 3) | `21` `17` | Bàn đầu ván, `Black's turn.`, hai lời nhắc, bàn sau nước đi |
| `02-an-chuoi-9x18` | Ăn chuỗi 9x18 của đề (ch. 3) | `m` `3` `c` `r 9` `B 14` `B 15` `B 22` `B 23` `t` `p` `9` `18` | Từ `Red's turn.` đến `Chaining possible.` và `Enter landing square:` |
| `03-ban-co-co-khung` | Bàn có khung và số ô (ch. 4) | `m` `2` `1` `0` `1` | Bàn có khung, dòng `Black: 12   Red: 12` |
| `04-chon-tu-danh-sach` | Chọn nước đi từ danh sách (ch. 4) | `m` `2` `3` `0` `1` `22` | `Pieces that can move: ...`, `Moves for 22:` và danh sách |
| `05-thong-bao-loi` | Thông báo lỗi chi tiết (ch. 4) | `m` `1` `21` `13` `9` `17` `abc` | Bốn dòng `Not a valid move! ...` và `Unknown command.` |
| `06-xoay-ban-luot-do` | Lượt Đỏ, xoay cả bàn lẫn số ô (ch. 4) | `m` `2` `1` `2` `2` `0` `1` `21` `17` | Bàn ở lượt Đỏ: Đỏ ở dưới, góc dưới trái là ô 29 |
| `07-bi-chan-het-nuoc` | Đỏ bị chặn hết nước (ch. 4) | `m` `3` `c` `r 1` `b 5` `b 6` `b 9` `b 10` `b 32` `p` `32` `28` | `Red has no legal moves.` và `Black wins!` |
| `08-cau-hoa` | Hai bên đồng ý hòa (ch. 4) | `m` `1` `d` `21` `17` `d` | `Black offers a draw...` và `Both players agreed to a draw.` |
| `09-menu-chinh` | Menu chính (ch. 4) | `m` | Menu 5 dòng sau `Game stopped.` |
| `10-bien-ban-va-di-lai` | Biên bản và đi lại (ch. 4) | `m` `1` `21` `17` `9` `13` `22` `18` `l` `u` `l` | `Moves so far:` (3 nước), `Took back the last move.`, danh sách còn 2 nước |
| `11-hoa-40-nuoc` | Tự hòa sau 40 nước (ch. 4) | **Dòng lệnh**, xem bên dưới | Cuối output: bàn cờ và dòng `40 moves each without a capture...` |
| `12-xep-the-co` | Trình xếp thế cờ (ch. 4) | `m` `3` `c` `r 15` `b 19` `b 27` `b 26` `b 17` `b 5` `t` | Bảng lệnh của trình xếp và bàn sau các lệnh |
| `13-cai-dat-bo-luat` | Trang cài đặt (ch. 4) | `m` `2` | Cả trang `Settings` với 6 dòng |
| `14-luat-tuy-chinh` | Trang luật tùy chỉnh (ch. 4) | `m` `2` `6` | Trang `Custom rules` với 8 dòng |
| `15-bat-buoc-an` | Bắt buộc ăn (ch. 4) | `m` `2` `4` `0` `3` `c` `b 22` `r 18` `b 30` `r 1` `p` `30` | `You have to capture this turn and the piece on square 30 cannot.` |
| `16-ban-10x10` | Bàn 10x10, 20 quân (ch. 4) | `m` `2` `1` `6` `1` `1` `0` `0` `1` | Bàn có khung 10x10, dòng `Black: 20   Red: 20` |
| `17-vua-bay-quan-x` | Vua bay, quân bị ăn hiện `x` (ch. 4) | `m` `2` `4` `4` `4` `4` `0` `3` `c` `B 29` `r 22` `r 10` `R 1` `p` `29` `18` `29` `15` | Thông báo lỗi ở `29 18`, rồi bàn có chữ `x` và `Chaining possible.` |
| `18-an-nhieu-nhat` | Luật ăn nhiều quân nhất (ch. 4) | `m` `2` `4` `4` `4` `0` `3` `c` `B 29` `r 22` `r 10` `b 32` `r 27` `R 1` `p` `32` `29` `18` | Hai dòng `You have to play the capture that takes the most pieces.` |
| `19-may-choi` | Chơi với máy (ch. 4) | `m` `2` `5` `0` `1` `21` `17` | `The computer plays ...` (nước máy chọn ngẫu nhiên, mỗi lần một khác) |

## Hình 11 (chạy bằng dòng lệnh)

Hình này cần 80 nước đi nên không nên gõ tay. Mở PowerShell trong thư mục `src` rồi chạy:

    java -jar Mars45.jar nc sm p main.asm < ..\tests\q9_forty_move_draw.in

Chụp phần cuối của kết quả. Ảnh này là cửa sổ terminal, không phải Run I/O, nên bạn có thể đổi chú thích hình cho khớp.
