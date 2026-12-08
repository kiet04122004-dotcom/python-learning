/* Interactive course catalogue for the existing Python Journey LMS. */
(() => {
  const weeks = [
    { n: 1, phase: 1, title: 'Bắt đầu với Python', subtitle: 'Môi trường · REPL · Terminal · Git', file: 'weeks/week-01-hello-python/README.md', goals: ['Cài và nhận biết Python 3.12+; chạy file từ terminal.', 'Dùng REPL để thử biểu thức và đọc thông báo lỗi.', 'Lưu thay đổi đầu tiên bằng Git.'], lessons: ['Python là gì và chạy chương trình ra sao?', 'Terminal, thư mục dự án và lệnh python.', 'print(), comment, biểu thức số học, Git và commit.'], code: 'print("Xin chào, Python!")\nprint(2 + 3 * 4)', task: 'Tạo chương trình giới thiệu bản thân, chạy từ terminal và lưu một commit có thông điệp rõ nghĩa.', quiz: ['Lệnh nào in nội dung ra màn hình?', ['input()', 'print()', 'type()'], 1, 'print() hiển thị giá trị; input() nhận dữ liệu người dùng.'], tags: 'python terminal repl git hello print' },
    { n: 2, phase: 1, title: 'Biến, kiểu dữ liệu và nhập xuất', subtitle: 'Variables · Types · Input/Output', file: 'weeks/week-02-variables-types/README.md', goals: ['Đặt tên biến dễ hiểu và phân biệt int, float, str, bool.', 'Nhận dữ liệu bằng input() và chuyển kiểu phù hợp.', 'Tạo output có định dạng bằng f-string.'], lessons: ['Biến là tên gắn với giá trị.', 'Kiểm tra kiểu bằng type(); input() luôn trả về chuỗi.', 'Chuyển kiểu an toàn và ghép dữ liệu vào f-string.'], code: 'ten = input("Tên bạn: ")\ntuoi = int(input("Tuổi: "))\nprint(f"Xin chào {ten}, năm sau bạn {tuoi + 1} tuổi.")', task: 'Hoàn thành ba bài tập biến, chuyển kiểu, tính toán từ input và mini-project thẻ sinh viên.', quiz: ['input() trả về kiểu dữ liệu nào?', ['int', 'str', 'bool'], 1, 'Kết quả của input() là str; cần chuyển kiểu khi muốn tính toán số.'], tags: 'variables int float str bool input type conversion f-string' },
    { n: 3, phase: 1, title: 'Điều kiện và kiểm tra dữ liệu', subtitle: 'if/elif/else · Boolean · Validation', file: 'weeks/week-03-conditionals/README.md', goals: ['Viết nhánh if/elif/else theo thứ tự dễ đọc.', 'Kết hợp and, or, not và phép so sánh.', 'Từ chối input sai trước khi xử lý.'], lessons: ['Điều kiện tạo các nhánh quyết định.', 'Giá trị Boolean và phép so sánh.', 'Kiểm tra ranh giới và báo lỗi input thân thiện.'], code: 'diem = 8.2\nif diem >= 8:\n    print("Tốt")\nelif diem >= 5:\n    print("Đạt")\nelse:\n    print("Cần luyện thêm")', task: 'Viết bộ kiểm tra điểm hoặc tuổi: phân loại đúng giá trị hợp lệ, sát ranh giới và ngoài phạm vi.', quiz: ['Khi cần kiểm tra nhiều khoảng điểm theo thứ tự, cấu trúc nào phù hợp?', ['if/elif/else', 'Chỉ dùng print()', 'Một vòng lặp vô hạn'], 0, 'if/elif/else giúp các nhánh loại trừ nhau và dừng ở nhánh đúng đầu tiên.'], tags: 'if elif else boolean and or not validation' },
    { n: 4, phase: 2, title: 'Chuỗi và xử lý văn bản', subtitle: 'Indexing · Slicing · Methods · Regex', file: 'weeks/week-04-strings/README.md', goals: ['Đọc ký tự bằng indexing và lấy đoạn bằng slicing.', 'Làm sạch, tách, thay thế và định dạng văn bản.', 'Dùng regex cho pattern có cấu trúc rõ ràng.'], lessons: ['Index bắt đầu từ 0; slice không gồm cận cuối.', 'strip(), split(), join(), replace() và f-string.', 're.search() tìm bên trong text; fullmatch() kiểm tra toàn chuỗi.'], code: 'ten = "  Linh Nguyen  "\nchuan_hoa = ten.strip().title()\nprint(chuan_hoa)\nprint(chuan_hoa[:4])', task: 'Tạo text analyzer nhỏ: chuẩn hóa input, đếm từ và kiểm tra mã tuần dạng W04 bằng regex.', quiz: ['Trong text[1:4], vị trí 4 có nằm trong kết quả không?', ['Có', 'Không', 'Chỉ khi chuỗi dài 4'], 1, 'Cận cuối của slice không được lấy.'], tags: 'string indexing slicing strip split join replace regex text' },
    { n: 5, phase: 2, title: 'List, tuple và dữ liệu tuần tự', subtitle: 'Lists · Tuples · Mutability · Unpacking', file: 'weeks/week-05-lists-tuples/README.md', goals: ['Thêm, đọc, sửa và xóa phần tử trong list.', 'Phân biệt list có thể đổi và tuple không thể đổi.', 'Dùng unpacking và comprehension đơn giản.'], lessons: ['List giữ thứ tự và có thể thay đổi.', 'Tuple phù hợp với nhóm giá trị cố định.', 'Slicing, unpacking và list comprehension dễ đọc.'], code: 'mon_hoc = ["Python", "Git"]\nmon_hoc.append("Testing")\nten_dau, *con_lai = mon_hoc\nprint(ten_dau, con_lai)', task: 'Quản lý danh sách việc cần làm: thêm, hoàn thành, xóa và hiển thị theo số thứ tự.', quiz: ['Kiểu nào phù hợp cho nhóm giá trị cố định không định sửa?', ['list', 'tuple', 'set'], 1, 'Tuple biểu đạt nhóm giá trị cố định; list dành cho dữ liệu thường xuyên cập nhật.'], tags: 'list tuple mutability unpacking comprehension' },
    { n: 6, phase: 2, title: 'Vòng lặp và xử lý nhiều dữ liệu', subtitle: 'for · while · enumerate · zip', file: 'weeks/week-06-loops/README.md', goals: ['Chọn for hoặc while phù hợp với bài toán.', 'Duyệt dữ liệu có chỉ số bằng enumerate().', 'Ghép các dãy song song bằng zip().'], lessons: ['Vòng for duyệt lần lượt các phần tử.', 'while lặp khi điều kiện còn đúng; tránh vòng lặp không kết thúc.', 'enumerate và zip giúp code rõ hơn việc tự tăng index.'], code: 'ten = ["An", "Bình"]\ndiem = [8, 9]\nfor so, (ban, diem_so) in enumerate(zip(ten, diem), start=1):\n    print(f"{so}. {ban}: {diem_so}")', task: 'Tính điểm trung bình của danh sách và in bảng xếp hạng bằng enumerate/zip.', quiz: ['Hàm nào trả về cả vị trí và giá trị khi duyệt list?', ['range()', 'enumerate()', 'zip()'], 1, 'enumerate() tạo cặp chỉ số và phần tử.'], tags: 'loops for while enumerate zip break continue' },
    { n: 7, phase: 2, title: 'Hàm và chia nhỏ bài toán', subtitle: 'Functions · Scope · Type hints', file: 'weeks/week-07-functions/README.md', goals: ['Viết hàm với tham số và giá trị trả về.', 'Chia việc lớn thành các hàm có trách nhiệm rõ.', 'Dùng scope và type hint ở mức cơ bản.'], lessons: ['def khai báo hàm; return gửi kết quả về nơi gọi.', 'Tham số mặc định và biến cục bộ.', 'Type hint hỗ trợ đọc hiểu nhưng không tự kiểm tra runtime.'], code: 'def tinh_tien_sau_thue(gia: float, thue: float = 0.1) -> float:\n    return gia * (1 + thue)\n\nprint(tinh_tien_sau_thue(100))', task: 'Tách chương trình hóa đơn thành hàm nhận input, tính tổng và in biên nhận.', quiz: ['return trong hàm dùng để làm gì?', ['Kết thúc file Python', 'Gửi giá trị về nơi gọi', 'In dữ liệu bắt buộc'], 1, 'return trả kết quả; print() chỉ hiển thị lên màn hình.'], tags: 'functions def return scope parameters type hints' },
    { n: 8, phase: 2, title: 'Dictionary, set và mô hình dữ liệu', subtitle: 'Dict · Set · Nested data', file: 'weeks/week-08-dicts-sets/README.md', goals: ['Lưu dữ liệu theo cặp khóa-giá trị bằng dict.', 'Dùng set để loại trùng và so sánh tập hợp.', 'Chọn cấu trúc dữ liệu theo cách cần truy cập.'], lessons: ['dict tra cứu theo khóa; get() xử lý khóa thiếu.', 'set chỉ giữ giá trị duy nhất và hỗ trợ giao/hợp.', 'Dữ liệu lồng nhau cần tên khóa mô tả rõ.'], code: 'hoc_vien = {"ten": "An", "diem": [8, 9]}\nprint(hoc_vien.get("ten", "Chưa có tên"))\nprint(set(["Python", "Git", "Python"]))', task: 'Tạo word counter dùng dict để đếm từ và set để tìm từ duy nhất.', quiz: ['Cấu trúc nào phù hợp để tra cứu số điện thoại bằng tên?', ['dict', 'tuple', 'float'], 0, 'dict ánh xạ khóa tên sang giá trị số điện thoại.'], tags: 'dictionary dict set nested data modeling get' },
    { n: 9, phase: 3, title: 'Dự án giữa kỳ', subtitle: 'Tổng hợp tuần 01–08', file: 'weeks/week-09-midterm-project/README.md', goals: ['Chọn vấn đề nhỏ có người dùng và kết quả quan sát được.', 'Phân rã logic thành hàm và chọn cấu trúc dữ liệu phù hợp.', 'Demo chương trình và giải thích lịch sử Git.'], lessons: ['Chốt phạm vi và luồng sử dụng.', 'Xây luồng chính trước, xử lý input sai sau.', 'Tự kiểm tra tình huống thường gặp và chuẩn bị demo.'], code: 'def tinh_tong(gia_tri: list[float]) -> float:\n    return sum(gia_tri)\n\nprint(tinh_tong([12.5, 8.0]))', task: 'Chọn một đề tài midterm trong repo; hoàn thiện luồng chính, README ngắn và demo chạy lại được.', quiz: ['Điều gì nên làm trước khi thêm nhiều tính năng phụ?', ['Chốt phạm vi và hoàn thiện luồng chính', 'Đổi toàn bộ tên file', 'Thêm thật nhiều class'], 0, 'Luồng chính chạy được là bằng chứng rõ nhất cho sản phẩm giữa kỳ.'], tags: 'midterm project integration functions data git' },
    { n: 10, phase: 4, title: 'File, CSV và JSON', subtitle: 'pathlib · Persistence', file: 'weeks/week-10-files-io/README.md', goals: ['Đọc và ghi file với context manager.', 'Dùng pathlib để thao tác đường dẫn.', 'Lưu và khôi phục dữ liệu CSV/JSON.'], lessons: ['with tự đóng file sau khi dùng.', 'Path ghép đường dẫn rõ ràng trên các hệ điều hành.', 'JSON phù hợp dữ liệu lồng nhau; CSV phù hợp bảng hàng/cột.'], code: 'from pathlib import Path\nimport json\n\nduong_dan = Path("data.json")\nduong_dan.write_text(json.dumps({"done": True}), encoding="utf-8")', task: 'Lưu dữ liệu ứng dụng vào JSON, rồi nạp lại khi chạy lần kế tiếp; xử lý trường hợp file chưa có.', quiz: ['Dữ liệu lồng nhau dạng dict/list nên lưu bằng gì?', ['JSON', 'Một tên file rỗng', 'print()'], 0, 'JSON biểu diễn được object và list lồng nhau.'], tags: 'files pathlib csv json persistence encoding' },
    { n: 11, phase: 4, title: 'Exception và gỡ lỗi', subtitle: 'Traceback · Defensive coding', file: 'weeks/week-11-exceptions/README.md', goals: ['Đọc traceback để tìm vị trí lỗi.', 'Bắt đúng exception có thể dự đoán.', 'Tái hiện bug và kiểm tra lại sau khi sửa.'], lessons: ['Traceback chỉ ra chuỗi lời gọi và dòng lỗi.', 'try/except chỉ bao vùng có thể lỗi; tránh bare except.', 'Tạo input nhỏ nhất tái hiện lỗi trước khi sửa.'], code: 'try:\n    tuoi = int("hai mươi")\nexcept ValueError as loi:\n    print(f"Tuổi cần là số: {loi}")', task: 'Mở một lỗi trong bài cũ, ghi input tái hiện, dòng gây lỗi, cách sửa và kết quả chạy lại.', quiz: ['Vì sao nên bắt ValueError cụ thể?', ['Để không che giấu mọi loại lỗi khác', 'Để chương trình luôn đúng', 'Để khỏi cần debug'], 0, 'Bắt lỗi cụ thể giúp lỗi ngoài dự kiến vẫn hiện ra và có thể được sửa.'], tags: 'exceptions traceback debugging try except ValueError' },
    { n: 12, phase: 4, title: 'Kiểm thử với pytest', subtitle: 'Arrange · Act · Assert', file: 'weeks/week-12-testing-pytest/README.md', goals: ['Viết test tự động cho hàm quan trọng.', 'Kiểm tra normal case, edge case và input sai.', 'Đọc kết quả pytest để xác định regression.'], lessons: ['Arrange chuẩn bị; Act gọi code; Assert kiểm tra kết quả.', 'Test tên rõ và tập trung vào hành vi.', 'Chạy test sau khi sửa để bảo vệ chức năng đã có.'], code: 'def cong(a, b):\n    return a + b\n\ndef test_cong_hai_so():\n    assert cong(2, 3) == 5', task: 'Viết tối thiểu năm test có ý nghĩa cho logic chính, gồm cả giá trị biên.', quiz: ['Một test tốt nên xác nhận điều gì?', ['Hành vi cụ thể của chương trình', 'Màu nền terminal', 'Tên máy tính'], 0, 'Test nên xác nhận kết quả hành vi có ý nghĩa với người dùng.'], tags: 'pytest tests assert arrange act edge case regression' },
    { n: 13, phase: 4, title: 'Module, CLI và HTTP API', subtitle: 'Imports · Packages · Dependencies', file: 'weeks/week-13-modules-cli-api/README.md', goals: ['Tách chương trình thành module dễ đọc.', 'Tạo lệnh CLI nhận tham số.', 'Gọi HTTP API và đọc JSON response cơ bản.'], lessons: ['Module gom hàm liên quan; import dùng lại code.', '__name__ == "__main__" tạo điểm chạy chương trình.', 'HTTP status và JSON giúp trao đổi dữ liệu với dịch vụ.'], code: 'def main() -> None:\n    print("Ứng dụng của tôi")\n\nif __name__ == "__main__":\n    main()', task: 'Tách ứng dụng thành hai module và thêm một lệnh CLI có tham số; ghi rõ cách chạy trong README.', quiz: ['Điều kiện __name__ == "__main__" làm gì?', ['Chạy main khi file được chạy trực tiếp', 'Cài Python', 'Tạo class'], 0, 'Khi file chạy trực tiếp, Python đặt __name__ là "__main__".'], tags: 'modules packages cli http api json main dependencies' },
    { n: 14, phase: 4, title: 'OOP nền tảng', subtitle: 'Class · Object · Composition', file: 'weeks/week-14-oop-essentials/README.md', goals: ['Mô tả đối tượng bằng class khi mô hình hóa rõ hơn.', 'Hiểu self, __init__ và thuộc tính.', 'Ưu tiên composition; hiểu inheritance cơ bản.'], lessons: ['Class là khuôn; object là một thực thể được tạo từ class.', '__init__ đặt dữ liệu ban đầu; method mô tả hành vi.', 'Composition ghép các đối tượng; inheritance biểu đạt quan hệ is-a.'], code: 'class HoiVien:\n    def __init__(self, ten: str) -> None:\n        self.ten = ten\n\n    def gioi_thieu(self) -> str:\n        return f"Xin chào, {self.ten}"', task: 'Mô hình hóa một phần nhỏ của dự án bằng class chỉ khi class làm dữ liệu/hành vi dễ hiểu hơn.', quiz: ['self thường đại diện cho điều gì?', ['Đối tượng hiện tại', 'Toàn bộ chương trình', 'Một thư viện ngoài'], 0, 'self tham chiếu object đang gọi method.'], tags: 'oop class object self init composition inheritance' },
    { n: 15, phase: 5, title: 'Capstone: dự án cuối khóa', subtitle: 'Tổng hợp · Tests · README · GitHub', file: 'weeks/week-15-capstone-project/README.md', goals: ['Kết hợp kiến thức Python nền tảng vào một dự án nhỏ có mục tiêu rõ ràng.', 'Kiểm thử luồng chính và các trường hợp biên; sửa lỗi dựa trên bằng chứng.', 'Hoàn thiện README, cách chạy dự án và lịch sử Git/GitHub.'], lessons: ['Chia yêu cầu capstone thành các chức năng nhỏ rồi hoàn thiện luồng chính trước.', 'Test giúp xác nhận hành vi sau mỗi lần sửa; ưu tiên các trường hợp người dùng có thể gặp.', 'README cần nêu mục tiêu, cách cài đặt, cách chạy và ví dụ kết quả.'], code: 'def tinh_trung_binh(diem: list[float]) -> float:\n    if not diem:\n        return 0.0\n    return sum(diem) / len(diem)\n\nprint(tinh_trung_binh([8, 9, 10]))', task: 'Hoàn thiện dự án cuối khóa: chạy lại test, xử lý ít nhất một trường hợp biên, viết README và lưu các mốc công việc bằng Git.', quiz: ['Bằng chứng nào giúp người khác chạy lại dự án dễ nhất?', ['README có hướng dẫn cài đặt và chạy', 'Ảnh nền terminal', 'Tên máy tính'], 0, 'README ghi rõ cách cài đặt và chạy giúp người khác tái hiện kết quả dự án.'], tags: 'capstone final project integration tests readme git github demo' }
  ];

  const esc = value => String(value).replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
  const accountKey = () => window.PythonJourneyCourseBridge?.accountKey?.() || 'guest';
  const storageKey = () => `PYTHON_JOURNEY_COURSE_V1:${accountKey()}`;
  let selected = 1;
  let data = {};
  const getProgress = n => data[n] || (data[n] = { done: false, quizPassed: false, quizTries: 0, note: '', saved: false });
  function persist() { try { localStorage.setItem(storageKey(), JSON.stringify(data)); } catch { /* Browser storage may be disabled. */ } }
  function load() { try { data = JSON.parse(localStorage.getItem(storageKey()) || '{}') || {}; } catch { data = {}; } }
  function syncCompletionFromBridge() {
    const isWeekDone = window.PythonJourneyCourseBridge?.isWeekDone;
    if (typeof isWeekDone !== 'function') return;
    weeks.forEach(week => { getProgress(week.n).done = Boolean(isWeekDone(week.n)); });
    persist();
  }
  function normalizeQuestion(value) {
    return String(value).toLocaleLowerCase('vi').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
  }
  function answerCourseQuestion(question) {
    const query = normalizeQuestion(question).trim();
    const weekMatch = query.match(/(?:tuan(?:\s+thu)?|week|w)\s*0?(\d{1,2})\b/);
    if (/^(xin chao|chao|hello|hi|hey)\b/.test(query)) {
      return { text: 'Chào bạn! Hãy hỏi theo chủ đề Python hoặc ghi số tuần, ví dụ: “Tóm tắt tuần 3” hay “Giải thích input()”.' };
    }
    if (/\b(input|str|chuyen kieu|type conversion)\b/.test(query)) {
      return { text: 'input() luôn trả về chuỗi str. Nếu cần tính toán, hãy kiểm tra dữ liệu trước rồi chuyển kiểu, ví dụ: tuoi = int(input("Tuổi: ")). Với đầu vào có thể sai, dùng try/except hoặc kiểm tra trước khi chuyển.', weekNum: 2 };
    }
    if (/\b(traceback|error|bug|loi|khong chay)\b/.test(query)) {
      return { text: 'Hãy đọc dòng cuối của traceback để biết loại lỗi, rồi kiểm tra dòng được chỉ ra và giá trị đầu vào. Bạn có thể dán thông báo lỗi cùng đoạn code ngắn; mình sẽ gợi ý từng bước để bạn tự tìm nguyên nhân.' };
    }
    if (weekMatch) {
      const number = Number(weekMatch[1]);
      const week = weeks.find(item => item.n === number);
      if (!week) return { text: 'Lộ trình trong trang có tuần 1–15. Hãy thử hỏi về một tuần trong khoảng đó.' };
      const goals = week.goals.map(goal => `• ${goal}`).join('\n');
      const lessons = week.lessons.map(lesson => `• ${lesson}`).join('\n');
      return { text: `Tuần ${String(number).padStart(2, '0')}: ${week.title}\n\nMục tiêu:\n${goals}\n\nNội dung chính:\n${lessons}\n\nThực hành: ${week.task}`, weekNum: number };
    }

    const ignored = new Set(['cac', 'cho', 'cua', 'gi', 'giup', 'hay', 'hoc', 'la', 'minh', 'mot', 'nao', 'noi', 'sao', 'the', 'toi', 've', 'voi', 'va', 'python']);
    const terms = [...new Set(query.split(/[^a-z0-9_]+/).filter(term => term.length > 2 && !ignored.has(term)))];
    const ranked = weeks.map(week => {
      const content = normalizeQuestion([week.title, week.subtitle, week.tags, ...week.goals, ...week.lessons, week.task].join(' '));
      const score = terms.reduce((total, term) => total + (content.includes(term) ? 1 : 0), 0);
      return { week, score };
    }).sort((a, b) => b.score - a.score);
    if (ranked[0]?.score > 0) {
      const week = ranked[0].week;
      return { text: `Chủ đề này gần nhất với tuần ${String(week.n).padStart(2, '0')} — ${week.title}.\n\n${week.lessons.slice(0, 2).map(lesson => `• ${lesson}`).join('\n')}\n\nBài thực hành: ${week.task}`, weekNum: week.n };
    }
    return { text: 'Mình chưa tìm thấy nội dung khớp trong tài liệu khóa học đang mở. Hãy nêu số tuần hoặc chủ đề cụ thể; nếu bạn gặp lỗi, gửi traceback và đoạn code ngắn để mình hướng dẫn cách kiểm tra.' };
  }
  function setupAssistant() {
    const assistantPanel = document.getElementById('journey-assistant-panel');
    const contactPanel = document.getElementById('journey-contact-panel');
    const assistantToggle = document.getElementById('journey-assistant-toggle');
    const contactToggle = document.getElementById('journey-contact-toggle');
    const messages = document.getElementById('journey-assistant-messages');
    const input = document.getElementById('journey-assistant-input');
    const form = document.getElementById('journey-assistant-form');
    if (!assistantPanel || !contactPanel || !assistantToggle || !contactToggle || !messages || !input || !form) return;

    const setPanel = (panel, toggle, open) => {
      panel.hidden = !open;
      toggle.setAttribute('aria-expanded', String(open));
    };
    const addMessage = (role, text, weekNum) => {
      const message = document.createElement('div');
      message.className = `journey-chat-message ${role === 'user' ? 'is-user' : 'is-assistant'}`;
      message.textContent = text;
      messages.append(message);
      if (role === 'assistant' && weekNum) {
        const action = document.createElement('button');
        action.type = 'button';
        action.className = 'journey-chat-action';
        action.textContent = `Mở tuần ${String(weekNum).padStart(2, '0')}`;
        action.addEventListener('click', () => window.PythonJourneyCourseBridge?.openPractice(weekNum));
        messages.append(action);
      }
      messages.scrollTop = messages.scrollHeight;
    };
    const sendQuestion = value => {
      const question = value.trim();
      if (!question) return;
      addMessage('user', question);
      const answer = answerCourseQuestion(question);
      addMessage('assistant', answer.text, answer.weekNum);
      input.value = '';
      input.focus();
    };

    assistantToggle.addEventListener('click', () => {
      const open = assistantPanel.hidden;
      setPanel(contactPanel, contactToggle, false);
      setPanel(assistantPanel, assistantToggle, open);
      if (open) input.focus();
    });
    contactToggle.addEventListener('click', () => {
      const open = contactPanel.hidden;
      setPanel(assistantPanel, assistantToggle, false);
      setPanel(contactPanel, contactToggle, open);
    });
    document.querySelector('[data-close-assistant]')?.addEventListener('click', () => setPanel(assistantPanel, assistantToggle, false));
    document.querySelector('[data-close-contact]')?.addEventListener('click', () => setPanel(contactPanel, contactToggle, false));
    form.addEventListener('submit', event => { event.preventDefault(); sendQuestion(input.value); });
    document.querySelectorAll('[data-assistant-prompt]').forEach(button => button.addEventListener('click', () => sendQuestion(button.dataset.assistantPrompt || '')));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape') {
        setPanel(assistantPanel, assistantToggle, false);
        setPanel(contactPanel, contactToggle, false);
      }
    });
  }
  function renderList() {
    const query = document.getElementById('course-search').value.trim().toLocaleLowerCase('vi');
    const phase = document.getElementById('course-phase-filter').value;
    const shown = weeks.filter(w => (phase === 'all' || String(w.phase) === phase) && `${w.title} ${w.subtitle} ${w.tags}`.toLocaleLowerCase('vi').includes(query));
    document.getElementById('course-visible-count').textContent = `${shown.length} tuần`;
    document.getElementById('course-week-list').innerHTML = shown.map(w => {
      const p = getProgress(w.n);
      return `<button type="button" class="course-week-button ${selected === w.n ? 'is-selected' : ''}" data-week="${w.n}" aria-current="${selected === w.n ? 'page' : 'false'}"><span class="course-week-number">W${String(w.n).padStart(2, '0')}</span><span class="course-week-label"><strong>${esc(w.title)}</strong><small>${esc(w.subtitle)}</small></span><span class="course-status ${p.done ? 'is-done' : ''}" aria-label="${p.done ? 'Hoàn thành' : 'Chưa hoàn thành'}">${p.done ? '✓' : '·'}</span></button>`;
    }).join('') || '<p class="course-empty">Không tìm thấy tuần phù hợp.</p>';
    document.getElementById('course-week-list').querySelectorAll('[data-week]').forEach(button => button.addEventListener('click', () => selectWeek(Number(button.dataset.week))));
  }
  function selectWeek(n) { selected = n; renderList(); renderLesson(); }
  function renderLesson() {
    const w = weeks.find(item => item.n === selected);
    const p = getProgress(selected);
    const progress = Math.round((weeks.filter(item => getProgress(item.n).done).length / weeks.length) * 100);
    document.getElementById('course-progress-count').textContent = `${weeks.filter(item => getProgress(item.n).done).length} / ${weeks.length}`;
    document.getElementById('course-quiz-count').textContent = weeks.filter(item => getProgress(item.n).quizPassed).length;
    const previous = weeks.find(item => item.n === selected - 1);
    const next = weeks.find(item => item.n === selected + 1);
    document.getElementById('course-lesson-panel').innerHTML = `
      <div class="course-lesson-top"><div><span class="course-phase-tag">GIAI ĐOẠN ${w.phase} · TUẦN ${String(w.n).padStart(2, '0')}</span><h2>${esc(w.title)}</h2><p>${esc(w.subtitle)}</p></div><button type="button" class="course-bookmark ${p.saved ? 'is-saved' : ''}" id="course-bookmark" aria-pressed="${p.saved}">${p.saved ? '★ Đã lưu' : '☆ Lưu tuần'}</button></div>
      <div class="course-meter"><span style="width:${progress}%"></span></div><div class="course-meter-caption">Tiến độ toàn khóa <strong>${progress}%</strong></div>
      <section class="course-block"><h3><span>01</span> Sau tuần này, bạn có thể</h3><ul class="course-goals">${w.goals.map(goal => `<li>${esc(goal)}</li>`).join('')}</ul></section>
      <section class="course-block"><h3><span>02</span> Bài học trọng tâm</h3><div class="course-concepts">${w.lessons.map((lesson, i) => `<article><span>${String(i + 1).padStart(2, '0')}</span><p>${esc(lesson)}</p></article>`).join('')}</div></section>
      <section class="course-block"><div class="course-block-head"><div><h3><span>03</span> Ví dụ Python</h3><p>Đọc từng dòng, dự đoán kết quả rồi thử chạy trên máy của bạn.</p></div><button type="button" class="course-copy" id="course-copy">Sao chép</button></div><pre class="course-code"><code>${esc(w.code)}</code></pre></section>
      <section class="course-practice"><div class="course-practice-icon">⌁</div><div><span>THỰC HÀNH</span><h3>Đến lượt bạn xây dựng</h3><p>${esc(w.task)}</p><div class="course-actions"><button type="button" class="course-primary" id="course-practice-button">Mở không gian luyện tập ↗</button><a href="${esc(w.file)}" target="_blank" rel="noopener">Tài liệu tuần trong dự án</a></div></div></section>
      <section class="course-block course-quiz"><h3><span>04</span> Tự kiểm tra</h3><p class="course-question">${esc(w.quiz[0])}</p><div class="course-options">${w.quiz[1].map((option, i) => `<label><input type="radio" name="course-answer" value="${i}" ${p.answer === i ? 'checked' : ''}><span>${esc(option)}</span></label>`).join('')}</div><div class="course-quiz-actions"><button type="button" class="course-secondary" id="course-check-answer">Kiểm tra đáp án</button><span id="course-quiz-feedback" class="${p.quizPassed ? 'is-correct' : ''}" role="status">${p.quizPassed ? `Đúng rồi! ${esc(w.quiz[3])}` : ''}</span></div></section>
      <section class="course-block"><h3><span>05</span> Ghi chú của bạn</h3><textarea id="course-note" class="course-note" rows="3" placeholder="Điều gì còn chưa rõ? Ghi lại để xem sau...">${esc(p.note)}</textarea><div class="course-note-footer"><span id="course-save-status">Tự lưu trên trình duyệt này</span><button type="button" class="course-complete ${p.done ? 'is-done' : ''}" id="course-complete" ${p.done || !p.quizPassed ? 'disabled' : ''}>${p.done ? '✓ Đã hoàn thành tuần' : p.quizPassed ? 'Đánh dấu hoàn thành tuần' : 'Hoàn thành quiz để kết thúc tuần'}</button></div></section>
      <div class="course-pagination"><button type="button" id="course-previous" ${previous ? '' : 'disabled'}>← ${previous ? `W${String(previous.n).padStart(2, '0')}` : 'Đầu lộ trình'}</button><span>W${String(w.n).padStart(2, '0')} / W15</span><button type="button" id="course-next" ${next ? '' : 'disabled'}>${next ? `W${String(next.n).padStart(2, '0')}` : 'Cuối lộ trình'} →</button></div>`;
    document.getElementById('course-bookmark').addEventListener('click', () => { p.saved = !p.saved; persist(); renderList(); renderLesson(); });
    document.getElementById('course-copy').addEventListener('click', async event => { try { await navigator.clipboard.writeText(w.code); event.currentTarget.textContent = 'Đã sao chép'; } catch { event.currentTarget.textContent = 'Hãy chọn và sao chép'; } });
    document.getElementById('course-practice-button').addEventListener('click', () => window.PythonJourneyCourseBridge?.openPractice(w.n));
    document.getElementById('course-note').addEventListener('input', event => { p.note = event.target.value; persist(); document.getElementById('course-save-status').textContent = 'Đã tự lưu'; });
    document.getElementById('course-check-answer').addEventListener('click', () => {
      const answer = document.querySelector('input[name="course-answer"]:checked');
      if (!answer) { document.getElementById('course-quiz-feedback').textContent = 'Chọn một đáp án trước nhé.'; return; }
      p.answer = Number(answer.value); p.quizTries += 1; p.quizPassed = p.answer === w.quiz[2]; persist(); renderList(); renderLesson();
      const feedback = document.getElementById('course-quiz-feedback'); feedback.className = p.quizPassed ? 'is-correct' : 'is-incorrect'; feedback.textContent = p.quizPassed ? `Chính xác! ${w.quiz[3]}` : 'Chưa đúng, xem lại bài học rồi thử lại nhé.';
    });
    document.getElementById('course-complete').addEventListener('click', () => { if (!p.quizPassed || p.done) return; p.done = true; persist(); window.PythonJourneyCourseBridge?.completeWeek(w.n); renderList(); renderLesson(); });
    document.getElementById('course-previous').addEventListener('click', () => previous && selectWeek(previous.n));
    document.getElementById('course-next').addEventListener('click', () => next && selectWeek(next.n));
  }
  function boot() {
    if (!document.getElementById('view-curriculum')) return;
    load();
    syncCompletionFromBridge();
    renderList(); renderLesson();
    setupAssistant();
    document.getElementById('course-search').addEventListener('input', renderList);
    document.getElementById('course-phase-filter').addEventListener('change', renderList);
    document.addEventListener('python-journey-account-changed', () => {
      load();
      syncCompletionFromBridge();
      renderList(); renderLesson();
    });
    document.addEventListener('python-journey-week-states-changed', () => {
      syncCompletionFromBridge();
      renderList(); renderLesson();
    });
    document.addEventListener('python-journey-week-state-changed', event => {
      const weekNum = Number(event.detail?.weekNum);
      if (!weeks.some(week => week.n === weekNum)) return;
      getProgress(weekNum).done = Boolean(event.detail.completed);
      persist(); renderList();
      if (selected === weekNum) renderLesson();
    });
    window.addEventListener('storage', event => { if (event.key === storageKey()) { load(); renderList(); renderLesson(); } });
  }
  window.addEventListener('DOMContentLoaded', boot);
})();

(() => {
  const randomBetween = (minimum, maximum) => Math.random() * (maximum - minimum) + minimum;
  const setStarPosition = star => {
    star.style.setProperty('--star-x', `${randomBetween(2, 98)}%`);
    star.style.setProperty('--star-y', `${randomBetween(4, 96)}%`);
  };
  function setupAmbientSky() {
    const starLayer = document.getElementById('twinkle-stars');
    if (!starLayer) return;

    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const stars = Array.from({ length: 28 }, () => {
      const star = document.createElement('span');
      star.className = 'twinkle-star';
      const duration = randomBetween(2.8, 6.8);
      star.style.setProperty('--star-size', `${randomBetween(1.5, 2.8)}px`);
      star.style.setProperty('--star-ray', `${randomBetween(6, 12)}px`);
      star.style.setProperty('--star-duration', `${duration}s`);
      star.style.setProperty('--star-delay', `-${randomBetween(0, duration)}s`);
      setStarPosition(star);
      if (!reducedMotion) star.addEventListener('animationiteration', () => setStarPosition(star));
      return star;
    });
    starLayer.replaceChildren(...stars);
  }
  window.addEventListener('DOMContentLoaded', setupAmbientSky);
})();
