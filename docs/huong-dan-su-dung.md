# Hướng dẫn sử dụng

Tài liệu đi từ cách cài đặt, chơi một ván theo luật của đề, tới các tùy chọn, luật nâng cao, chơi với máy và các công cụ kiểm thử. Phần 1 đến 4 là đủ để chạy và chấm phần bắt buộc; các phần sau dành cho phần mở rộng.

**Mục lục**

1. [Chuẩn bị](#1-chuẩn-bị)
2. [Chạy chương trình](#2-chạy-chương-trình)
3. [Bàn cờ và số ô](#3-bàn-cờ-và-số-ô)
4. [Ván khởi động: chơi theo đúng đề](#4-ván-khởi-động-chơi-theo-đúng-đề)
5. [Menu chính](#5-menu-chính)
6. [Lệnh trong ván](#6-lệnh-trong-ván)
7. [Cài đặt hiển thị và cách nhập](#7-cài-đặt-hiển-thị-và-cách-nhập)
8. [Bộ luật và luật tùy chỉnh](#8-bộ-luật-và-luật-tùy-chỉnh)
9. [Chơi với máy](#9-chơi-với-máy)
10. [Xếp thế cờ](#10-xếp-thế-cờ)
11. [Giao diện xem lại ván (Python)](#11-giao-diện-xem-lại-ván-python)
12. [Kiểm thử](#12-kiểm-thử)
13. [Biên dịch báo cáo](#13-biên-dịch-báo-cáo)
14. [Lỗi thường gặp](#14-lỗi-thường-gặp)
15. [Bảng tra nhanh](#15-bảng-tra-nhanh)

---

## 1. Chuẩn bị

| Cần gì | Dùng để | Kiểm tra |
|---|---|---|
| Java 8 trở lên | chạy MARS | `java -version` |
| MARS 4.5 (`Mars4_5.jar` hoặc `Mars45.jar`) | chạy chương trình MIPS | — |
| Python 3 có tkinter | giao diện xem lại ván (mục 11) | `python -c "import tkinter"` |
| pytest | chạy các ván mẫu (mục 12) | `python -m pytest --version` |
| XeLaTeX, latexmk | biên dịch báo cáo (mục 13) | `latexmk -v` |

Chỉ hai dòng đầu là bắt buộc. Python cài từ python.org trên Windows đã có sẵn tkinter; pytest cài bằng `pip install pytest`.

**Lấy mã nguồn**

```
git clone https://github.com/NexoZegknost/Checker-Boardgame-MIPS-Assembly.git
```

hoặc trên trang repo bấm **Code → Download ZIP** rồi giải nén.

**Đặt file MARS.** File `.jar` không nằm trong repo. Chép nó vào một trong ba chỗ: `tools/`, `src/` hoặc thư mục gốc của repo. Các script Python tự tìm file tên `Mars*.jar` ở ba chỗ này; muốn chỉ đường dẫn khác thì đặt biến môi trường `MARS_JAR`.

**Các thư mục chính**

```
src/          mã nguồn MIPS (13 file .asm + include/constants.inc)
tests/        test hồi quy (.in/.out) và tests/games (các ván trọn vẹn)
scripts/      gui.py, mars.py, run_tests.sh, fuzz/
docs/         hướng dẫn, thiết kế, kịch bản demo, ôn vấn đáp
report/       báo cáo LaTeX
```

---

## 2. Chạy chương trình

### 2.1. Trong MARS (giao diện)

1. Mở file `.jar` của MARS.
2. Vào menu **Settings**, bật hai mục:
   - **Assemble all files in directory**: chương trình gồm nhiều file, thiếu mục này MARS chỉ dịch `main.asm` và báo lỗi thiếu nhãn (`game_run`, `board_reset`...).
   - **Initialize Program Counter to global 'main' if defined**: để chương trình bắt đầu từ nhãn `main`.
   
   Hai mục này được MARS nhớ cho các lần mở sau.
3. **File → Open**, chọn `src/main.asm`.
4. **Run → Assemble** (F3), rồi **Run → Go** (F5).
5. Gõ ở khung **Run I/O** phía dưới, mỗi lần gõ xong bấm Enter.

Muốn chạy lại từ đầu: bấm **Reset** (F12) rồi **Go**, hoặc Assemble lại.

### 2.2. Bằng dòng lệnh

Đứng trong thư mục `src`:

```
cd src
java -jar Mars45.jar nc sm p main.asm
```

Đổi `Mars45.jar` thành đúng tên và đường dẫn file của bạn (ví dụ `..\tools\Mars4_5.jar`). Ý nghĩa ba tham số:

| Tham số | Ý nghĩa |
|---|---|
| `nc` | không in dòng bản quyền của MARS |
| `sm` | bắt đầu chạy từ nhãn `main` |
| `p` | dịch mọi file `.asm` cùng thư mục với `main.asm` |

Có thể nạp sẵn nước đi từ file, mỗi dòng một câu trả lời:

```
java -jar Mars45.jar nc sm p main.asm < ..\tests\games\test_001\input.txt
```

File nạp vào phải chơi tới hết ván (hoặc kết thúc bằng `m` rồi `0`). Nếu hết dữ liệu khi chương trình còn đang hỏi, MARS sẽ báo lỗi đọc.

---

## 3. Bàn cờ và số ô

Bàn cờ in ra như sau (đây là bàn lúc bắt đầu):

```
_ r _ r _ r _ r
r _ r _ r _ r _
_ r _ r _ r _ r
0 _ 0 _ 0 _ 0 _
_ 0 _ 0 _ 0 _ 0
b _ b _ b _ b _
_ b _ b _ b _ b
b _ b _ b _ b _
```

| Ký tự | Nghĩa |
|---|---|
| `_` | ô sáng, không bao giờ dùng tới |
| `0` | ô tối còn trống |
| `b`, `r` | quân thường của Đen, Đỏ |
| `B`, `R` | vua của Đen, Đỏ |
| `x` | quân vừa bị ăn, chưa nhấc khỏi bàn (chỉ có ở một số bộ luật, mục 8) |

Đen ở dưới và đi trước. Chỉ 32 ô tối được dùng, đánh số từ trái sang phải, từ trên xuống:

```
    1     2     3     4
 5     6     7     8
    9    10    11    12
13    14    15    16
   17    18    19    20
21    22    23    24
   25    26    27    28
29    30    31    32
```

Mẹo: hàng chẵn (tính từ 1) bắt đầu bằng ô tối ở cột đầu. Nếu thấy khó đếm, bật kiểu bàn có khung ở mục 7, khi đó mỗi ô in sẵn số của nó.

---

## 4. Ván khởi động: chơi theo đúng đề

Mở chương trình là vào ván ngay. Ván này giữ đúng luật và đúng câu chữ trong đề, phù hợp khi chấm phần bắt buộc.

### 4.1. Đi một nước

Gõ số ô có quân muốn đi, Enter, rồi số ô muốn tới, Enter:

```
Black's turn.
Enter starting square: 21
Enter landing square: 17
```

Bàn cờ được in lại và tới lượt bên kia. Quân thường chỉ đi chéo một ô **về phía trước** (Đen đi lên, Đỏ đi xuống) vào ô trống.

### 4.2. Nước đi sai

Chương trình luôn hỏi đủ hai ô rồi mới kiểm tra. Sai thì báo và hỏi lại từ đầu, bàn cờ không đổi:

```
Enter starting square: 21
Enter landing square: 13
Not a valid move! Try again.
Enter starting square:
```

Bị coi là sai khi: ô xuất phát trống, có quân của đối phương, quân đó không được đi tới ô đáp (sai hướng, không chéo, quá xa, ô đáp có quân), hoặc số ô nằm ngoài 1–32. Gõ một chữ không phải lệnh (mục 6) thì chương trình báo `Unknown command.` và hỏi lại.

### 4.3. Ăn quân

Nếu ô chéo kề phía trước có quân đối phương và ô ngay sau nó trống thì nhảy qua để ăn. Ví dụ quân Đen ở 18, quân Đỏ ở 14, ô 9 trống: gõ `18` rồi `9`.

```
Captured Red's piece.
```

Ăn quân là **không bắt buộc** ở luật của đề: có thể ăn được mà vẫn chọn đi nước khác.

### 4.4. Ăn chuỗi

Nếu sau khi ăn, quân đó còn ăn tiếp được thì **bắt buộc** phải ăn tiếp. Chương trình in bàn, báo `Chaining possible.` và chỉ hỏi ô đáp tiếp theo (quân đi vẫn là quân vừa ăn):

```
Captured Black's piece.
(bàn cờ)
Chaining possible.
Enter landing square: 27
```

Gõ ô khác thì bị báo `Not a valid move! Try again.` và hỏi lại ô đáp; không thể bỏ chuỗi giữa chừng.

### 4.5. Phong vua

Quân thường tới hàng cuối (Đen tới hàng trên cùng, Đỏ tới hàng dưới cùng) thành vua, in là `B` hoặc `R`. Vua đi và ăn được cả tiến lẫn lùi, mỗi bước vẫn một ô. Nếu quân được phong **trong lúc ăn chuỗi**, nó thành vua ngay và có thể ăn lùi tiếp trong cùng lượt.

### 4.6. Kết thúc

Bên tới lượt mà không còn nước đi hợp lệ (hết quân, hoặc còn quân nhưng bị chặn hết) là thua. Chương trình in bàn cuối, rồi `Black wins!` hoặc `Red wins!` và dừng.

Muốn rời ván này để vào menu: gõ `m` thay cho số ô.

---

## 5. Menu chính

Gõ `m` trong ván khởi động sẽ hiện:

```
=== Checkers ===

 1) New game
 2) Settings
 3) Set up a position
 4) How to play
 0) Quit
>
```

| Chọn | Tác dụng |
|---|---|
| `1` | ván mới với các tùy chọn đang bật |
| `2` | cài đặt (mục 7–9) |
| `3` | xếp thế cờ (mục 10) |
| `4` | tóm tắt luật chơi |
| `0` | thoát chương trình |

**Ván mở từ menu khác ván khởi động ở chỗ:**

- Ô xuất phát sai bị báo ngay, không hỏi ô đáp, và có nói lý do:
  ```
  Not a valid move! Square 13 is not on a diagonal from square 21. Try again.
  Not a valid move! The piece on square 9 belongs to Red. Try again.
  Not a valid move! You must keep capturing with the piece on square 15. Try again.
  ```
- Có thêm dòng báo phong vua (`Red's man becomes a king.`) và lý do thua (`Black has no pieces left.`, `Black has no legal moves.`).
- Hết ván thì hỏi `Type l to see the moves of this game, or press Enter to continue:` rồi quay về menu thay vì dừng chương trình.

---

## 6. Lệnh trong ván

Ở bất kỳ lời nhắc nhập ô nào (cả ván khởi động lẫn ván từ menu), có thể gõ một lệnh thay cho số ô. Chữ hoa hay thường đều được.

| Lệnh | Tác dụng |
|---|---|
| `h` | in danh sách lệnh |
| `l` | in biên bản các nước đã đi |
| `u` | đi lại |
| `d` | cầu hòa, hoặc nhận lời cầu hòa của đối thủ |
| `r` | chơi lại ván này từ đầu |
| `m` hoặc `q` | rời ván, mở menu |

**Biên bản (`l`)** ghi mỗi lượt một dòng theo ký hiệu chuẩn: `-` là đi thường, `x` là ăn; các bước của một chuỗi ăn nằm chung dòng.

```
Moves so far:
  1. Black 22-18
  2. Red   9-14
  3. Black 18x9
  4. Red   5x14 ...
```

**Đi lại (`u`)**

- Bình thường: quay về đầu lượt của bên vừa đi, tức là bên đó được đi lại.
- Đang giữa một chuỗi ăn: chỉ hủy các bước đã ăn trong lượt này.
- Khi chơi với máy: lùi luôn cả nước của máy, bạn được đi lại nước của mình.
- Nhớ được 200 lượt gần nhất. Hết thì báo `There is nothing to take back.`

**Cầu hòa (`d`)**

1. Bên đang đi gõ `d`: `Black offers a draw. Red can accept by typing d.` Sau đó bên này vẫn phải đi nước của mình.
2. Tới lượt đối phương, nếu gõ `d` thì ván hòa. Nếu đi nước khác, lời cầu hòa hết hiệu lực.

Ngoài ra ván **tự hòa** khi cả hai bên đi 40 nước mỗi bên mà không có nước ăn nào và không có quân thường nào di chuyển (thường gặp khi chỉ còn vua đuổi nhau).

**Chơi lại (`r`)** đưa bàn về thế lúc bắt đầu ván. Nếu ván được mở từ trình xếp thế cờ thì quay về thế đã xếp.

---

## 7. Cài đặt hiển thị và cách nhập

Menu chính → `2`:

```
Settings (pick a line to change it)
 1) Board style  : plain, light squares as _
 2) Point of view: Black always at the bottom
 3) Move entry   : type the starting and landing squares
 4) Rules        : assignment (capturing is optional)
 5) Red is played: by a second player
 6) Custom rules...
 0) Back
```

Gõ số của một dòng để chuyển dòng đó sang giá trị kế tiếp (hết thì quay vòng về giá trị đầu). Gõ `0` để quay lại menu. Các tùy chọn có hiệu lực từ ván tiếp theo mở bằng **New game** và giữ nguyên tới khi thoát chương trình.

### 7.1. Board style

| Giá trị | Kết quả |
|---|---|
| `plain, light squares as _` | như mục 3 (mặc định) |
| `framed, with square numbers` | bàn có khung, mỗi ô tối in kèm số ô, dưới bàn có số quân mỗi bên |
| `plain, light squares left blank` | giống hệt mẫu trong đề, ô sáng để trống |

Kiểu có khung:

```
  +----+----+----+----+----+----+----+----+
  |    | 1 r|    | 2 r|    | 3 r|    | 4 r|
  +----+----+----+----+----+----+----+----+
  | 5 r|    | 6 r|    | 7 r|    | 8 r|    |
  ...
  |29 b|    |30 b|    |31 b|    |32 b|    |
  +----+----+----+----+----+----+----+----+
  Black: 12   Red: 12
```

Ô tối trống in là `.` thay cho `0` để dễ nhìn.

### 7.2. Point of view

| Giá trị | Kết quả |
|---|---|
| `Black always at the bottom` | bàn cố định (mặc định) |
| `board turns to the player to move` | tới lượt Đỏ thì bàn xoay 180°, Đỏ thấy quân mình đi lên. Số ô vẫn theo phía Đen |
| `board and square numbers turn...` | xoay cả bàn lẫn số ô: với Đỏ, ô góc dưới trái cũng là 29 |

Ở giá trị thứ ba, Đỏ gõ số ô theo cách đánh số từ phía mình. Biên bản (`l`) vẫn ghi theo số ô chuẩn. Khi chơi với máy, bàn không xoay.

### 7.3. Move entry: chọn từ danh sách

Đổi dòng 3 thành `choose a piece, then a move from a list`:

```
Black's turn.
Pieces that can move: 21 22 23 24
Choose a piece: 22
Moves for 22:
 1) 22-17
 2) 22-18
 0) choose another piece
Your choice: 2
```

Gõ `0` để chọn quân khác. Khi đang ăn chuỗi, chương trình in thẳng danh sách nước ăn của quân đó và không có lựa chọn `0`. Các lệnh ở mục 6 vẫn gõ được ở cả hai lời nhắc.

---

## 8. Bộ luật và luật tùy chỉnh

### 8.1. Bộ luật có sẵn (Settings → dòng 4)

| Bộ luật | Bàn | Bắt buộc ăn | Ăn nhiều nhất | Vua bay | Quân thường ăn lùi | Phong vua giữa chuỗi | Quân bị ăn nhấc khi |
|---|---|---|---|---|---|---|---|
| assignment (mặc định) | 8×8 | không | không | không | không | có | ngay |
| English | 8×8 | có | không | không | không | có | ngay |
| International | 10×10, 20 quân | có | có | có | có | không | hết lượt |
| Brazilian | 8×8 | có | có | có | có | không | hết lượt |
| Russian | 8×8 | có | không | có | có | có | hết lượt |

Giải thích các luật:

- **Bắt buộc ăn**: có nước ăn thì phải ăn, nước đi thường bị từ chối.
- **Ăn nhiều nhất**: trong các cách ăn, phải chọn chuỗi ăn được nhiều quân nhất.
- **Vua bay**: vua đi bao nhiêu ô cũng được theo một đường chéo trống; khi ăn, vua có thể đứng xa quân bị ăn và đáp xuống bất kỳ ô trống nào phía sau nó. Ở luật Russian, nếu có ô đáp từ đó ăn tiếp được thì phải đáp vào ô đó.
- **Quân thường ăn lùi**: quân thường được nhảy ăn cả về phía sau (nhưng vẫn chỉ đi thường về phía trước).
- **Phong vua giữa chuỗi**: nếu "không", quân chạm hàng cuối giữa chuỗi mà còn ăn tiếp được thì vẫn là quân thường; chỉ được phong khi nước đi kết thúc ở hàng cuối.
- **Quân bị ăn nhấc khi hết lượt**: trong một chuỗi ăn, quân đã bị ăn vẫn đứng trên bàn (in là `x`) tới hết lượt, vẫn chắn đường và không bị nhảy qua lần thứ hai.

### 8.2. Bàn 10×10

Số ô là 1–50, mỗi hàng 5 ô tối, đánh số cùng quy tắc với bàn 8×8 (góc dưới trái là ô 46). Kiểu bàn có khung đặc biệt hữu ích ở đây.

### 8.3. Custom rules (Settings → dòng 6)

```
Custom rules (pick a line to change it)
 1) Board                : 8x8, 12 men each
 2) Mandatory capture    : off
 3) Longest capture first: off
 4) Flying kings         : off
 5) Men capture backwards: off
 6) Men move backwards   : off
 7) A man is crowned     : as soon as it reaches the last row
 8) Jumped pieces go     : at once
 0) Back
```

Trang này bật tắt từng luật riêng lẻ. Mở trang sẽ lấy giá trị của bộ luật đang chọn; đổi bất kỳ dòng nào thì dòng **Rules** ở trang trước chuyển thành `custom`. Dòng 1 có thêm lựa chọn 10×10 với 15 quân mỗi bên (3 hàng). Bật **Longest capture first** sẽ tự bật luôn **Mandatory capture**.

Ví dụ: muốn luật Anh nhưng có vua bay, chọn **Rules** = English rồi vào **Custom rules**, gõ `4`.

---

## 9. Chơi với máy

Settings → dòng 5 **Red is played**:

| Giá trị | Máy |
|---|---|
| `by a second player` | không có máy, hai người chơi (mặc định) |
| `by the computer, easy` | chọn ngẫu nhiên một nước hợp lệ |
| `by the computer, medium` | tính trước 2 lượt |
| `by the computer, hard` | tính trước 4 lượt |

Bạn luôn cầm Đen và đi trước. Mỗi nước của máy được in ra, ví dụ `The computer plays 9-13.` Máy tuân theo đúng bộ luật đang chọn.

- `u` lùi cả nước của máy lẫn nước của bạn.
- `d` hỏi máy có chịu hòa không; máy chỉ đồng ý khi nó đang yếu thế hơn.
- Mức khó chạy khá lâu trong MARS (vài giây mỗi nước, lâu hơn với bàn 10×10 và luật ăn nhiều nhất). Nếu MARS có vẻ đứng, hãy chờ hoặc tăng tốc độ chạy bằng thanh trượt **Run speed** về mức tối đa.

---

## 10. Xếp thế cờ

Menu chính → `3`. Bàn bắt đầu trống, luôn hiển thị theo phía Đen và số ô chuẩn.

| Lệnh | Tác dụng |
|---|---|
| `b 14` / `r 9` | đặt quân thường Đen / Đỏ vào ô |
| `B 14` / `R 9` | đặt vua Đen / Đỏ |
| `x 14` | bỏ quân ở ô 14 |
| `c` | xóa cả bàn |
| `s` | xếp lại thế ban đầu |
| `t` | đổi bên đi trước |
| `p` | bắt đầu chơi từ thế này |
| `q` | về menu |

Chữ hoa/thường ở `b r B R` có nghĩa (thường = quân, hoa = vua); các lệnh còn lại không phân biệt. Không thể đặt quân thường lên đúng hàng mà nó sẽ được phong vua. Thế cờ được chơi với bộ luật và các tùy chọn đang chọn trong Settings.

**Ví dụ 1: ăn chuỗi ở mục 2.2 của đề**

```
r 9, B 14, B 15, B 22, B 23, t, p
```

Sau đó Đỏ gõ `9`, `18`: ăn quân ở 14, chương trình báo `Chaining possible.`. Từ 18 có hai cách ăn tiếp: gõ `25` (ăn quân ở 22) hoặc `27` (ăn quân ở 23). Gõ ô khác như `17` sẽ bị từ chối.

**Ví dụ 2: phong vua giữa chuỗi (hình 8 của đề)**

```
r 15, b 19, b 27, b 26, b 17, t, p
```

Đỏ gõ `15`, `24`, rồi `31` (thành vua), `22`, `13`: chuỗi `15x24 24x31 31x22 22x13`, Đỏ thắng.

**Ví dụ 3: bị chặn hết nước**

```
b 5, r 1, p
```

Đen chỉ còn một quân ở 5 và ô 1 bị Đỏ chiếm, nên Đen thua ngay: `Black has no legal moves.`

**Ví dụ 4: luật ăn nhiều nhất** (chọn Rules = Brazilian trước)

```
B 29, r 22, r 10, R 1, p
```

Gõ `29`, `18` bị từ chối vì chỉ ăn được một quân; gõ `29`, `15` rồi `6` để ăn hai quân.

---

## 11. Giao diện xem lại ván (Python)

`scripts/gui.py` vẽ bàn cờ bằng hình và cho xem từng nước của các ván trong `tests/games`.

**Mở giao diện** (đứng ở thư mục gốc của repo):

```
python scripts\gui.py
```

(Trên macOS/Linux: `python3 scripts/gui.py`.)

| Thành phần | Tác dụng |
|---|---|
| ô **Test** | chọn ván |
| **expected.txt** | bàn cờ lấy từ kết quả mong đợi của ván |
| **Chạy MARS** | chạy chương trình trong `src/` với `input.txt` và dựng ván từ chính đầu ra của nó. Dòng bên dưới cho biết đầu ra có khớp `expected.txt` không (cần Java và file MARS, mục 1) |
| `\|<` `<` `>` `>\|` hoặc phím ← → | về đầu, lùi, tiến, tới cuối |
| danh sách **Nước đã đi** | bấm một dòng để nhảy tới bước đó; nước sai ghi `(sai)` |
| **Tự chạy** | tự phát lại từng nước, bấm lần nữa để dừng |

Hai ô của nước đang xem được tô vàng; vua có chấm vàng ở giữa.

**Thêm một ván mới để xem**

1. Tạo thư mục, ví dụ `tests/games/test_006`.
2. Viết `input.txt`: mỗi dòng là một câu trả lời cho ván khởi động (ô xuất phát, ô đáp, ô đáp khi ăn chuỗi...), chơi tới khi có người thắng. Chỉ dùng số ô, không dùng lệnh.
3. Tạo `expected.txt` từ chính chương trình (đứng ở thư mục gốc):
   ```
   python -c "import sys; sys.path.insert(0,'scripts'); from mars import run_game; open('tests/games/test_006/expected.txt','w',newline='\n').write(run_game('tests/games/test_006/input.txt'))"
   ```
4. Mở lại giao diện, ván mới xuất hiện trong danh sách. Nó cũng tự được thêm vào bộ test ở mục 12.

Chỉ làm bước 3 khi đã chắc chương trình chạy đúng ván đó, vì `expected.txt` là chuẩn để so cho các lần sau.

---

## 12. Kiểm thử

### 12.1. Các ván trọn vẹn (pytest)

```
python -m pytest tests -v
```

Chạy từng ván trong `tests/games` bằng MARS và so đầu ra **từng ký tự** với `expected.txt`. Kết quả mỗi lần chạy được ghi vào `output_mips.txt` trong thư mục của ván; khi sai, pytest in ra các dòng khác nhau.

### 12.2. Test hồi quy

```
./scripts/run_tests.sh                   # chạy tất cả
./scripts/run_tests.sh q7_draw_offer     # một test
UPDATE=1 ./scripts/run_tests.sh          # ghi lại .out sau khi cố ý đổi giao diện
```

Mỗi test là cặp `tests/<tên>.in` (những gì gõ vào) và `tests/<tên>.out` (toàn bộ màn hình mong đợi), tên bắt đầu bằng mã yêu cầu (`m3_...`, `q5_...`, `a4_...`). Script viết cho bash: trên Windows chạy trong **Git Bash**. Nếu file MARS không ở `tools/Mars.jar` thì chỉ đường:

```
MARS_JAR=src/Mars45.jar ./scripts/run_tests.sh
```

Chỉ dùng `UPDATE=1` khi đã xem kỹ thay đổi là đúng, vì lệnh này ghi đè kết quả mong đợi.

### 12.3. Đối chiếu ngẫu nhiên

`scripts/fuzz/` có một mô hình luật chơi viết lại bằng Python (`ref.py`), độc lập với mã MIPS.

```
cd scripts/fuzz
python fuzz.py 0 20                          # 20 ván ngẫu nhiên, luật của đề
python fuzz.py 0 20 --cfg russian --list --persp 2
python fuzz_ai.py brazil 2 0 3               # 3 ván đấu với máy mức 2
```

`fuzz.py` cho mô hình chơi ngẫu nhiên (có xen nước sai), đưa cùng các phím đó vào chương trình và so từng bàn cờ. `--cfg` chọn bộ luật (`base`, `english`, `intl`, `brazil`, `russian` và vài tổ hợp tùy chỉnh), `--list` dùng kiểu nhập danh sách, `--persp` chọn góc nhìn 0/1/2. `fuzz_ai.py` kiểm tra mọi nước máy đi có hợp lệ không. Ván nào lệch sẽ được lưu thành `fail_<số>.in` để chạy lại.

### 12.4. Trên GitHub

Mỗi lần push, GitHub Actions chạy cả test hồi quy và các ván trọn vẹn. Xem kết quả ở tab **Actions** của repo.

---

## 13. Biên dịch báo cáo

1. Điền họ tên, MSSV, lớp, giảng viên trong `report/config/meta.tex`.
2. Biên dịch:
   ```
   cd report
   latexmk -xelatex main.tex
   ```
   Kết quả là `report/main.pdf`. Báo cáo dùng font Times New Roman và Consolas nếu máy có, không thì tự đổi sang Liberation Serif và DejaVu Sans Mono.

Cấu trúc thư mục báo cáo xem ở `report/README.md`. Muốn sửa một chương thì sửa file tương ứng trong `report/chapters/`.

---

## 14. Lỗi thường gặp

| Triệu chứng | Nguyên nhân và cách xử lý |
|---|---|
| `Error: Unable to access jarfile ...` | sai tên hoặc đường dẫn file MARS. Gõ `dir` để xem đúng tên (ví dụ `Mars45.jar` chứ không phải `Mars4_5.jar`) |
| `'java' is not recognized ...` | chưa cài Java hoặc chưa có trong PATH |
| MARS báo `Symbol "game_run" not found` hoặc tương tự | chưa bật **Assemble all files in directory**, hoặc chạy dòng lệnh thiếu tham số `p` |
| MARS chạy nhưng không in gì, hoặc báo lỗi ở địa chỉ lạ | chưa bật **Initialize Program Counter to global 'main'**, hoặc thiếu tham số `sm` |
| MARS không tìm thấy `include/constants.inc` | mở đúng `src/main.asm` và giữ nguyên thư mục `src/include`; khi chạy dòng lệnh, đứng trong thư mục `src` |
| Gõ đúng mà vẫn `Not a valid move!` | kiểm tra lại số ô theo sơ đồ ở mục 3 (hoặc bật bàn có khung); quân thường không đi lùi; ô đáp phải trống |
| Lỗi đọc dữ liệu ở cuối khi nạp file | file nước đi hết trước khi ván kết thúc. Thêm nước cho tới khi có người thắng, hoặc kết thúc bằng `m` rồi `0` |
| Máy "đứng" khi chơi mức khó | máy đang tính; chờ thêm hoặc kéo **Run speed** lên tối đa |
| `No module named 'tkinter'` khi mở giao diện | cài Python từ python.org (có sẵn tkinter); trên Linux cài gói `python3-tk` |
| Giao diện báo `Mars.jar not found` ở chế độ Chạy MARS | chép file MARS vào `tools/`, `src/` hoặc thư mục gốc, hoặc đặt biến `MARS_JAR` |
| `git pull` báo `unable to unlink ...` | file đang mở trong chương trình khác (MARS, trình đọc PDF). Đóng lại rồi chạy lại |

---

## 15. Bảng tra nhanh

| Muốn | Làm |
|---|---|
| Chạy chương trình | `cd src` → `java -jar Mars45.jar nc sm p main.asm` |
| Đi một nước | gõ ô xuất phát, Enter, ô đáp, Enter |
| Mở menu | gõ `m` thay cho số ô |
| Thấy số ô trên bàn | Settings → `1` (framed) |
| Đi lại / chơi lại | `u` / `r` |
| Xem biên bản | `l` |
| Cầu hòa | `d` (đối phương gõ `d` để nhận) |
| Luật Anh đầy đủ | Settings → `4` một lần (English) |
| Bàn 10×10 | Settings → `4` hai lần (International) |
| Chơi với máy | Settings → `5` (mỗi lần gõ tăng một mức) |
| Xếp thế cờ | menu → `3`, đặt quân, `p` |
| Xem lại ván bằng hình | `python scripts\gui.py` |
| Chạy các ván mẫu | `python -m pytest tests -v` |
| Chạy test hồi quy | Git Bash: `./scripts/run_tests.sh` |
