# nctopt-lab

Kiểm chứng số học chính xác (số nguyên/`Fraction`, thư viện chuẩn thuần) các con số
headline của nghiên cứu **tổng hợp tối ưu chứng minh được mạch khả nghịch 4-bit theo
chi phí lượng tử NCT** (NOT/CNOT/Toffoli).

Nguồn duy nhất đã đọc: abstract arXiv:2612.43432 (Kamil Szczepanik, Krzysztof
Podlaski; nộp 27/12/2026). Lab **không** tái lập phương pháp gốc; nó hình thức hoá
những gì các con số đã công bố hàm ý, chặn được, hoặc còn để ngỏ. Abstract không nêu:
chi phí tuyệt đối của từng mạch đã công bố/tối ưu, cách 22 mạch tối ưu sẵn chia giữa
hai nhóm (đã tối ưu chi phí hay chưa), tổng số benchmark tồn tại ngoài 38 hàm kiểm
chứng được mạch đã công bố, phân phối thời gian dưới trần 20 giây, hay phần cứng đo.

Số liệu abstract công bố: áp dụng cho **38** benchmark kiểm chứng được mạch NCT đã
công bố (chưa mạch nào từng được chứng minh tối ưu); **22** mạch đã công bố hoá ra tối
ưu; **16** mạch mới rẻ hơn — **12** hàm mà mạch cũ đã được tối ưu theo chi phí lượng tử
rẻ hơn **1–4**, **4** hàm mạch cũ chưa tối ưu theo chi phí rẻ hơn **3–38**; mỗi optimum
tìm và chứng minh trong **dưới 20 giây**.

## Phát hiện chính

- **22/38 = 11/19 ≈ 57,9% tối ưu sẵn, 16/38 = 8/19 ≈ 42,1% rẻ hơn được.** Nhưng
  khoảng Wilson 95% cho tỉ lệ tối ưu sẵn là [42,2%; 72,1%] — chứa cả 50%, nên tỉ lệ
  tổng quát chưa ghim chặt; con số chắc là đếm 22/38 trên tập đã chọn lọc (chỉ hàm
  kiểm chứng được mạch cũ), không phải tỉ lệ trên mọi benchmark 4-bit.
- **Tỉ lệ rẻ hơn theo từng nhóm không suy ra được từ abstract.** Abstract không chia
  22 mạch tối ưu sẵn theo nhóm: nếu `a` mạch trong số đó thuộc nhóm đã tối ưu chi phí
  (`a` từ 0 tới 22), tỉ lệ rẻ hơn của nhóm đã tối ưu nằm trong [35,3%; 100%] còn nhóm
  chưa tối ưu trong [15,4%; 100%]; với `a ≤ 16` nhóm đã tối ưu có tỉ lệ rẻ hơn *cao
  hơn*, với `a ≥ 17` thì ngược lại. Đọc "12 so với 4" thành "nhóm đã tối ưu còn nhiều
  chỗ cải thiện hơn" là không có cơ sở nếu thiếu mẫu số nhóm.
- **Tổng tiết kiệm bị chặn trong [24; 200]** (nhóm đã tối ưu 12–48, nhóm chưa tối ưu
  12–152); trung bình mỗi benchmark [0,63; 5,26], mỗi mạch rẻ hơn [1,5; 12,5]. Chỉ
  **4/16 mạch rẻ hơn thuộc nhóm chưa tối ưu nhưng có thể đóng tới 92,7% tổng tiết
  kiệm** (ít nhất 20,0%) — headline bị chi phối bởi 4 hàm, không phải 12 hàm kia.
  Trung vị tiết kiệm trên 38 benchmark đúng bằng **0** (22 hàm tiết kiệm 0): mean và
  median kể hai câu chuyện khác nhau. Hai khoảng tiết kiệm chồng nhau ở 3–4, nên một
  mức tiết kiệm 3 hay 4 không tự nó cho biết thuộc nhóm nào.
- **Tiết kiệm tương đối không đọc được.** Abstract không cho chi phí mạch cũ: tiết
  kiệm 38 chỉ chặn được tương đối ≤ 38/39 ≈ 97,4% (nếu chi phí tối ưu ≥ 1) và không
  có cận dưới dương nào — cùng mức tiết kiệm 38 có thể là gần như toàn bộ chi phí
  hoặc một phần nhỏ của mạch cũ rất đắt. Tương tự tiết kiệm 1 là ≤ 50% tương đối.
- **Dưới 20 giây là trần, không phải phân phối.** Tổng 38 optimum < 760 giây (12 phút
  40) theo thứ tự, nhưng abstract không cho trung bình/trung vị/phần cứng. Không gian
  hàm khả nghịch 4-bit là 16! = 20.922.789.888.000 ≈ 2,09×10¹³; quét ngây thơ toàn bộ
  trong 20 giây cần > 1,05×10¹² hàm/giây (đồ chơi: ở 10⁹/giây mất ~5,81 giờ, ở
  10⁶/giây ~242 ngày) — bảng tiền tính + cận dưới của phương pháp là thứ làm nên con
  số 20 giây, không phải liệt kê thô.
- **Đồ chơi census cổng:** trên 4 đường có 4 vị trí NOT + 12 CNOT + 12 Toffoli = 28
  vị trí cổng; mạch dài L có 28^L chuỗi cổng (L=5: 17.210.368; L=10:
  296.196.766.695.424) — chứng minh tối ưu là bài toán cắt tỉa không gian này bằng cận
  dưới, và abstract không nêu độ dài/chi phí mạch tối ưu để đối chiếu.
- **Đồ chơi mở rộng:** không gian hàm nhân 518.918.400× từ 3 lên 4 bit và ~1,26×10²²×
  từ 4 lên 5 bit (32!/16!) — trần 20 giây ở 4 bit không ngoại suy tuyến tính lên 5 bit
  được; abstract cũng chỉ tuyên bố cho 4-bit.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 17 test
python3 benchmarks/run_benchmarks.py       # 7 bảng
```

## English summary

Exact-arithmetic checks (stdlib only, `Fraction`-exact) of the headline numbers in
arXiv:2612.43432 (provably optimal 4-bit NCT reversible-circuit synthesis). Abstract
only; no reimplementation. Findings: 22/38 published circuits already optimal
(Wilson 95% [42.2%; 72.1%], includes 50%); per-group cheaper-rates are undetermined
because the 22 optimal are never split by group (optimised-group rate anywhere in
[35.3%; 100%], ordering flips at split 17); total saving bounded in [24; 200] with
the 4 unoptimised benchmarks possibly contributing up to 92.7% of it and median
saving exactly 0; relative savings unknowable without published costs (saving 38 is
at most 97.4% relative, no positive lower bound); <20 s each bounds the 38 total
under 760 s, while a naive scan of all 16! functions in 20 s would need
>1.05×10¹² functions/s; 28 NCT gate placements on 4 lines; 4→5-bit space grows
~1.26×10²²×, so the 20 s bound does not extrapolate.
