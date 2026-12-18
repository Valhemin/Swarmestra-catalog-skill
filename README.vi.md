# Swarmestra Catalog

[English](README.md) · **Tiếng Việt**

Swarmestra Catalog là thư viện hướng dẫn cho các trợ lý AI trong Swarmestra. Bạn chọn vai trò phù hợp với công việc và mô tả kết quả mình muốn. Trợ lý sẽ lập kế hoạch, kiểm tra kết quả và giải thích những vấn đề cần bạn quyết định.

## Bắt đầu từ một ý tưởng

Mở thư mục dự án trong Swarmestra. Với dự án mới, hãy chọn một thư mục trống. Chọn [Fullstack Developer](fullstack-developer/ROLE.md) và mô tả cách bạn muốn khách hàng sử dụng ứng dụng.

> Tôi có một tiệm tóc và muốn khách có thể đặt lịch trên điện thoại. Khách cần biết ngay mình đã đặt lịch thành công. Hãy xây dựng ứng dụng, kiểm thử rồi hướng dẫn tôi dùng thử.

Theo [quy trình phát triển ứng dụng](_shared/skills/idea-to-app/SKILL.md), trợ lý tự chọn công nghệ phù hợp, xây dựng từng chức năng và chạy kiểm thử. Nếu tiệm vẫn nhận lịch qua điện thoại, trợ lý có thể hỏi nhân viên ghi các cuộc hẹn đó vào đâu.

Câu trả lời quyết định cách ứng dụng tránh đặt trùng giờ. Trong [ví dụ về tiệm tóc](_shared/skills/idea-to-app/references/booking.md), trợ lý còn kiểm tra điều gì xảy ra khi hai khách chọn cùng một giờ, khi mất kết nối ngay sau khi đặt và khi một người tìm cách xem lịch của người khác.

Nếu bạn đang cân nhắc các phương án, chỉ cần nói “Tôi muốn trao đổi về ý tưởng trước, chưa cần viết mã.”

**Ứng dụng có giúp nhân viên tiệm tóc tiết kiệm thời gian không?** Trợ lý có thể bắt đầu với một lịch trống, thiết lập giờ mở cửa rồi kiểm tra xem khách và nhân viên có thấy cùng một cuộc hẹn hay không. Tiệm có thể so sánh thời gian nhân viên dành cho việc đặt lịch trên mỗi 100 cuộc hẹn được xác nhận trước và sau khi đưa ứng dụng vào sử dụng. [Đánh giá hiệu quả của sản phẩm](_shared/skills/idea-to-app/references/product-validation.md)

## Theo dõi hoạt động và chuẩn bị phát hành

**Khách thường dừng ở bước nào?** Trợ lý có thể đối chiếu số lượt bắt đầu đặt lịch, chọn giờ và nhận xác nhận với số lịch thực sự đã lưu. Trợ lý dùng dữ liệu mẫu để phát hiện các sự kiện bị bỏ sót, ghi trùng hoặc vẫn được gửi sau khi khách từ chối theo dõi. Bạn cần cho phép thu thập dữ liệu phân tích tùy chọn. Hệ thống cũng phải tôn trọng lựa chọn của từng khách hàng. [Cách đo lường](_shared/skills/product-telemetry/SKILL.md) · [Kiểm tra cách ghi nhận sự kiện](_shared/skills/product-telemetry/references/verification.md)

**Nếu ứng dụng báo đặt lịch thành công nhưng tiệm lại không thấy cuộc hẹn thì sao?** Trợ lý kiểm tra xem hệ thống có phát hiện được sự cố không, ai nhận cảnh báo và nhân viên có thể kiểm tra lịch hẹn sau khi khôi phục bằng cách nào. [Giám sát và xử lý sự cố](_shared/skills/product-telemetry/references/operations.md)

**Ứng dụng đã sẵn sàng đón khách chưa?** Trợ lý đánh giá phiên bản sắp phát hành và môi trường sẽ chạy ứng dụng. Việc đánh giá bao gồm các thao tác chính của người dùng, cách đưa phiên bản mới đến người dùng, bảo mật, vận hành và khôi phục sau sự cố. Trợ lý nêu rõ kết quả đã kiểm chứng và những rủi ro còn lại. Ví dụ, nếu mới thử gửi tin nhắn bằng dịch vụ mô phỏng, vẫn cần kiểm tra xem tin nhắn thật có đến được điện thoại của khách hay không. Trợ lý chỉ triển khai khi bạn cho phép. [Điều kiện triển khai](_shared/skills/production-readiness/references/deployment.md) · [Kiểm tra trước khi phát hành](_shared/skills/release-readiness/references/evidence.md#production-assessment)

## Tra cứu theo công việc

| Công việc | Tài liệu |
|---|---|
| Bắt đầu dự án hoặc tìm hiểu mã nguồn có sẵn | [Xây dựng chức năng đầu tiên](_shared/skills/project-foundation/SKILL.md) · [Sơ đồ dự án](_shared/skills/context-engineering/references/project-map.md) |
| Tổ chức mã nguồn để dễ bảo trì | [Ranh giới giữa các mô-đun](_shared/skills/codebase-design/SKILL.md) · [Thành phần giao diện dùng chung](_shared/skills/codebase-design/references/components.md) · [Quy ước viết mã và chú thích](_shared/skills/codebase-design/references/implementation.md) |
| Tìm nguyên nhân lỗi và kiểm tra bản sửa | [Quy trình gỡ lỗi](_shared/skills/systematic-debugging/SKILL.md) · [Rà soát thay đổi](_shared/skills/ai-code-review/SKILL.md) |
| Bảo vệ dữ liệu và ứng dụng | [Phân quyền và xử lý dữ liệu](_shared/skills/secure-implementation/SKILL.md) · [Bảo vệ bản phát hành và kiểm tra bản cập nhật](_shared/skills/app-hardening/SKILL.md) |
| Tự động hóa kiểm thử | [Chọn phạm vi theo loại dự án](_shared/skills/test-case-planning/references/project-profiles.md) · [Thiết kế ca kiểm thử](_shared/skills/test-case-planning/SKILL.md) · [Đối chiếu kết quả](_shared/skills/test-case-planning/references/automation.md) |
| Quyết định phát hành | [Đánh giá kết quả kiểm thử](_shared/skills/release-readiness/SKILL.md) · [Đánh giá khả năng vận hành](_shared/skills/production-readiness/SKILL.md) · [Đối chiếu bản phát hành với báo cáo](_shared/skills/release-readiness/references/evidence.md) |
| Vận hành và hỗ trợ người dùng | [Triển khai từng bước và khôi phục](_shared/skills/production-readiness/references/rollout.md) · [Tiếp nhận phản ánh](support-responder/ROLE.md) |
| Đánh giá trợ lý AI | [AI Engineer](ai-engineer/ROLE.md) · [So sánh hai phiên bản](_shared/skills/agent-evals/SKILL.md) · [Đánh giá từng kết quả](_shared/skills/output-eval/SKILL.md) |

## Swarmestra sử dụng thư viện như thế nào?

**Vai trò (role)** xác định trách nhiệm của trợ lý và những kỹ năng được cài cùng vai trò đó. **Kỹ năng (skill)** hướng dẫn cách hoàn thành một công việc cụ thể. **Quy tắc (rule)** nêu các yêu cầu mà trợ lý cần tuân thủ.

Khi bạn chọn một vai trò, Swarmestra đọc `ROLE.md` và sao chép toàn bộ thư mục của từng kỹ năng riêng cũng như các kỹ năng dùng chung được liệt kê trong `shared-skills`. Chẳng hạn, [Architecture Reviewer](architect-reviewer/ROLE.md) có kỹ năng riêng về [mô hình hóa nghiệp vụ](architect-reviewer/skills/domain-modeling/SKILL.md) và dùng chung [kỹ năng quản lý ngữ cảnh](_shared/skills/context-engineering/SKILL.md) với các vai trò khác. Việc gọi từng kỹ năng phụ thuộc vào yêu cầu, mô hình và cấu hình của công cụ đang sử dụng.

Bạn có thể tra cứu vai trò theo tên (`name`), lĩnh vực (`domain`) hoặc mô tả (`description`) trong `roles[]` của [index.json](index.json). Mỗi `id` tương ứng với một thư mục. Một số vai trò có thêm trường `model-tier` để gợi ý mức năng lực cần thiết (`light`, `standard` hoặc `deep`). Bạn chọn mô hình trong công cụ đang dùng. Trường `skills` của vai trò liệt kê các kỹ năng có sẵn. Ở phiên bản 1 của định dạng chỉ mục, `skills[id]` ở cấp cao nhất chứa mô tả kỹ năng. Nếu ID nằm trong `shared`, hãy xem `_shared/skills/<id>/SKILL.md`. Các kỹ năng riêng nằm ở `<role>/skills/<id>/SKILL.md`.

Ứng dụng Swarmestra trên máy tính đồng bộ thư viện từ nhánh mặc định của kho mã. Bạn cũng có thể cài riêng các gói của bên thứ ba được liệt kê trong [marketplace.json](marketplace.json).

### Cách áp dụng quy tắc

Mỗi [quy tắc](_rules) lấy tên tệp làm ID, bỏ phần mở rộng `.md`. Swarmestra ưu tiên thiết lập của không gian làm việc hiện tại, sau đó đến thiết lập chung và cuối cùng là giá trị mặc định.

- `default: on` phù hợp với nguyên tắc dùng rộng rãi, chẳng hạn như [kiểm chứng kết quả trước khi hoàn tất](_rules/verify-before-done.md).
- `default: off` yêu cầu trường `when` mô tả tình huống áp dụng. Ứng dụng có thể tự bật một số quy tắc đã được hỗ trợ, chẳng hạn như [React](_rules/stack-react.md) khi dự án dùng gói `react`. Để tự nhận diện một ID mới, ứng dụng cần có cơ chế tương ứng.

Với mỗi yêu cầu, bộ định tuyến lọc các quy tắc đang bật dựa trên tên, phần mở đầu, thông tin định tuyến và đặc điểm của dự án. Nếu một quy tắc cần áp dụng cho mọi yêu cầu, hãy bật và ghim quy tắc đó trong không gian làm việc.

## Dùng một vai trò trong công cụ AI khác

[Công cụ xuất cấu hình](scripts/export.py) tạo thư mục dự án mới cho vai trò bạn chọn. Ví dụ, để bắt đầu xây dựng ứng dụng đặt lịch với Codex và React, hãy chạy lệnh sau từ thư mục gốc của thư viện. Bạn cần Python 3.9 trở lên.

```sh
python3 -I scripts/export.py codex fullstack-developer ../salon-codex --rule stack-react
```

Mở thư mục `salon-codex` vừa tạo trong Codex và bắt đầu một phiên mới. Kiểm tra xem hướng dẫn dự án đã ghi đúng vai trò Fullstack Developer và danh sách kỹ năng đã có `idea-to-app` chưa. Sau đó, bạn có thể dùng yêu cầu đặt lịch ở đầu bài.

Để dùng công cụ khác, thay `codex` bằng giá trị ở cột thứ hai và chọn một thư mục mới nằm ngoài thư viện. Với dự án có sẵn, hãy xuất cấu hình ra thư mục riêng, đọc lại hướng dẫn rồi hợp nhất các tệp cần thiết, bao gồm cả thư mục ẩn và giấy phép đi kèm.

| Công cụ | Tham số | Tệp hướng dẫn dự án | Thư mục kỹ năng |
|---|---|---|---|
| Codex | `codex` | `AGENTS.md` | `.agents/skills` |
| Claude Code | `claude` | `CLAUDE.md` | `.claude/skills` |
| Gemini CLI | `gemini` | `GEMINI.md` | `.gemini/skills` |
| GitHub Copilot | `copilot` | `.github/copilot-instructions.md` | `.github/skills` |
| Cursor | `cursor` | `AGENTS.md` | `.cursor/skills` |
| OpenCode | `opencode` | `AGENTS.md` | `.opencode/skills` |
| Antigravity | `antigravity` | `GEMINI.md` | `.agents/skills` |

Bản xuất gồm hướng dẫn cho vai trò, các quy tắc bật mặc định và toàn bộ kỹ năng của vai trò cùng tài liệu đi kèm. Bạn có thể thêm từng quy tắc bằng cách lặp lại `--rule` hoặc bỏ tùy chọn này để dùng cấu hình mặc định. Danh sách quy tắc được chốt khi xuất. Ứng dụng Swarmestra trên máy tính có thể chọn quy tắc theo từng yêu cầu và đồng bộ các bản cập nhật. Bạn quản lý tài khoản, mô hình và quyền truy cập trong công cụ đang dùng.

Với Gemini CLI, Copilot và Antigravity, các kỹ năng chỉ dùng khi bạn yêu cầu được lưu trong `.swarmestra/manual/`. Khi cần, hãy yêu cầu trợ lý đọc đúng đường dẫn ghi trong tệp hướng dẫn dự án.

## Đóng góp cho thư viện

Xem [hướng dẫn dành cho người đóng góp và trợ lý AI](AGENTS.md) trước khi chỉnh sửa. Hãy sửa tệp nguồn rồi tạo lại chỉ mục. Với nội dung kế thừa, giữ giấy phép đi kèm và cập nhật [danh sách nguồn](SOURCES.md).

| Nội dung | Cách khai báo |
|---|---|
| Vai trò | Chọn tên hiển thị riêng và ID viết thường, dùng dấu gạch nối giữa các từ. Tạo `<id>/ROLE.md` với `name`, `description`, `domain` và phần hướng dẫn. Ghi `shared-skills` trên một dòng, phân cách các ID bằng dấu phẩy. |
| Kỹ năng | Dùng ID duy nhất trong thư viện, tối đa 64 ký tự, gồm chữ thường ASCII, chữ số và dấu gạch nối giữa các từ. Đặt `name` trùng tên thư mục. Trong `description`, mô tả công việc và thời điểm sử dụng trên một dòng. |
| Quy tắc | Khai báo `name`, `category`, `description`, `default` và thêm `when` nếu mặc định tắt. |

Viết mỗi trường định tuyến ở đầu dòng trong khối siêu dữ liệu giữa hai dấu `---`. Dùng dấu nháy để bao quanh giá trị có chứa dấu hai chấm theo sau là khoảng trắng. Trong `SKILL.md`, nêu đầu vào, các bước thực hiện, cách xử lý lỗi và cách xác minh kết quả. Dùng đường dẫn tương đối đến tài liệu trong `references/` của cùng kỹ năng. Tránh liên kết tượng trưng.

### Kiểm tra thay đổi

Cập nhật [các tình huống kiểm thử](tests/skill-cases.jsonl) cùng với kỹ năng. Từ thư mục gốc của kho mã, chạy các lệnh sau với Python 3.9 trở lên và Node.js 22.

```sh
python3 -I scripts/index.py
python3 -I scripts/check.py
python3 -I tests/test_catalog.py
node _shared/skills/anti-slop/slopcheck.mjs --self-test
node _shared/skills/anti-slop/ref.mjs --self-test
```

Lệnh đầu tạo lại `index.json`. Các lệnh còn lại kiểm tra tính nhất quán của thư viện, tài nguyên, tình huống kiểm thử và công cụ đi kèm. Nếu muốn phát hiện chỉ mục đã lỗi thời, hãy bắt đầu từ lệnh thứ hai.

### Kiểm tra tích hợp với ứng dụng Swarmestra

Bài [kiểm thử tích hợp](tests/desktop-routing.mjs) cần Node.js 24 và mã nguồn ứng dụng đã cài các gói phụ thuộc. Thay `/path/to/desktop` bằng đường dẫn đến thư mục mã nguồn ứng dụng.

```sh
node tests/desktop-routing.mjs /path/to/desktop
```

Trong môi trường Electron mô phỏng, bộ kiểm thử đối chiếu các tệp trong `.agents/skills` và `.claude/skills` với hướng dẫn mà Swarmestra chuẩn bị cho từng công cụ. Các tình huống bằng tiếng Việt và tiếng Anh kiểm tra cách ứng dụng chuyển vai trò, cung cấp kỹ năng và chọn quy tắc, kể cả khi yêu cầu nằm ngoài phạm vi hoặc dự án có thiết lập riêng. Để đánh giá câu trả lời của mô hình, hãy làm theo hướng dẫn ở phần tiếp theo.

Để thử thay đổi cục bộ, bài kiểm thử dùng bộ nhớ đệm mới và đặt `SWARMESTRA_CATALOG` trỏ đến thư mục thư viện đang chỉnh sửa. Khi chạy ứng dụng từ mã nguồn, bản đã đồng bộ trong bộ nhớ đệm được ưu tiên hơn đường dẫn này.

### Đánh giá với mô hình AI

Mỗi dòng trong bộ tình huống kiểm thử có hai yêu cầu. Trợ lý nên dùng kỹ năng đang xét cho `prompt` và xử lý yêu cầu gần giống trong `near_miss` mà không gọi kỹ năng đó.

1. Chuẩn bị dữ liệu mẫu, chẳng hạn như lịch trống và một API mô phỏng tình huống mất phản hồi sau khi lưu. Chạy hai yêu cầu trong hai phiên mới với cùng cấu hình.
2. Xem nhật ký thực thi để xác định kỹ năng nào đã được gọi. Riêng `improve-codebase-architecture`, hãy gọi đích danh kỹ năng trong tình huống cần dùng.
3. Đối chiếu tệp đầu ra hoặc trạng thái thực tế với `expected`. Chỉ dùng đáp án khi chấm kết quả. Với `near_miss`, đánh giá theo chính yêu cầu đó.
4. Khi so sánh hai phiên bản, giữ nguyên mô hình, quyền truy cập và dữ liệu đầu vào. Ghi nhận cả những lần chạy bị chặn, gọi nhầm hoặc bỏ sót kỹ năng.

Kỹ năng `improve-codebase-architecture` dùng `disable-model-invocation: true` cho Claude Code, Cursor, OpenCode và `policy.allow_implicit_invocation: false` trong `agents/openai.yaml` cho Codex. Một số công cụ chỉ hỗ trợ các trường chuẩn của Agent Skills nên có thể báo lỗi khi gặp trường mở rộng này.

### Đối chiếu kết quả đã chấm

Trong một thư mục kiểm thử riêng, lưu mỗi lượt chạy thành một dòng trong `runs.jsonl`. Giữ nguyên `skill` và `role` của tình huống. Trong trường `prompt`, ghi nguyên văn yêu cầu đã gửi cho trợ lý, kể cả khi yêu cầu đó lấy từ `near_miss`. Mỗi tệp chỉ chứa kết quả của một `model` và một `revision`.

| Trường | Nội dung |
|---|---|
| `trial` | Số thứ tự lượt chạy cho từng yêu cầu, từ 1 đến N |
| `loaded` | Danh sách ID của các kỹ năng đã được gọi theo nhật ký thực thi. Có thể là `[]` |
| `grade` | Kết quả do người đánh giá hoặc công cụ chấm ghi nhận, gồm `pass`, `fail` hoặc `blocked` |
| `evidence` | Đường dẫn tương đối đến tệp lưu bằng chứng của từng lượt chạy trong cùng thư mục. Ẩn dữ liệu nhạy cảm và nêu lý do nếu lượt chạy bị chặn |

Để kiểm tra ba lượt chạy cho mỗi yêu cầu của kỹ năng `agent-evals`, hãy chạy lệnh sau từ thư mục gốc. Thay `runs.jsonl` bằng đường dẫn đến tệp kết quả.

```sh
python3 -I scripts/eval.py runs.jsonl --skill agent-evals --trials 3
```

Bỏ `--skill agent-evals` để kiểm tra toàn bộ thư viện. Lệnh trả về mã khác 0 nếu thiếu lượt chạy, có lượt bị chặn, trợ lý chọn sai kỹ năng hoặc kết quả không đạt. Mỗi lượt chạy cần có tệp bằng chứng riêng. Công cụ sẽ báo lỗi nếu nhiều lượt cùng trỏ đến một tệp, kể cả qua liên kết cứng. Khi chấm, hãy đối chiếu nội dung tệp với nhật ký thực thi. Một lượt có thể vừa chọn sai kỹ năng vừa cho kết quả không đạt.
