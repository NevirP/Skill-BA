# Stakeholder communication

## Contents

1. Default voice
2. Internal chat
3. Recommendation and confirmation
4. Status and follow-up
5. External email
6. Meeting agenda and decision log
7. Ownership and RACI
8. Language conventions

## 1. Default voice

Use concise, natural Vietnamese for internal Conative communication:

- lead with the point;
- give only enough context to support the decision;
- separate fact from recommendation;
- state the requested response or next action;
- avoid ceremonial or overly formal wording;
- keep exact technical field names when necessary.

Do not add facts, action labels, deadlines or commitments that the user did not provide.

## 2. Internal chat

Pattern:

> Em đã kiểm tra [scope/source]. Hiện tại [confirmed finding].  
> Em đề xuất [direction] vì [short reason].  
> Nhờ anh/chị confirm giúp em [specific decision/question].

For a short send-ready message, return only the message. Do not explain how it was drafted.

## 3. Recommendation and confirmation

Use:

1. Current rule/finding.
2. Problem or ambiguity.
3. Proposed direction.
4. Impact.
5. Confirmation request.

Example structure:

> Hiện tại Conative đang [current behavior]. Tuy nhiên [problem].  
> Em đề xuất chốt theo hướng [rule], áp dụng cho [scope]. Khi đó [impact].  
> Anh/chị xem hướng này có phù hợp không ạ?

When a rule has contradictions, do not hide them:

> Em thấy TH2 và TH3 đang cùng match khi [condition], nhưng kết quả lại khác nhau. Mình cần chốt ưu tiên hoặc sửa điều kiện trước khi dev implement.

## 4. Status and follow-up

State:

- what was completed;
- what was sent and when, if known;
- current blocker;
- owner;
- requested follow-up;
- why it matters now.

Do not say “follow up” without a concrete ask such as requesting the schema, confirming access date, or assigning the next owner.

Pattern:

> Team đã gửi [artifact/question] cho [party], nhưng hiện chưa nhận được phản hồi. Nhờ anh [owner] hỗ trợ follow up để xác nhận [specific item] hoặc xin [document/access]. Thông tin này đang cần để [unblocked work].

## 5. External email

Structure:

1. Subject with purpose.
2. Brief context and evidence of prior research.
3. Concise findings.
4. Numbered questions/requests.
5. Why the information is needed.
6. Polite close and next step.

Tone:

- informed, collaborative and specific;
- avoid claiming the vendor lacks a capability merely because it was not found;
- do not overwhelm with the full internal analysis;
- ask for schema, examples or confirmation in a form the recipient can act on.

Useful wording:

> We reviewed your current documentation and found [capability]. To complete the Conative integration design for the customer environment, could you please confirm [customer-specific detail] and provide [artifact]?

## 6. Meeting agenda and decision log

Agenda:

| Topic | Decision needed | Owner/input | Preparation |
| --- | --- | --- | --- |

End meeting notes with:

| ID | Decision/action | Owner | Due date | Status |
| --- | --- | --- | --- | --- |

Distinguish a decision from an action. Record open questions separately.

## 7. Ownership and RACI

Do not answer “BA owns everything.” Break the work down:

| Work | Typical BA role | Other primary roles |
| --- | --- | --- |
| Business definition and scope | Responsible/Accountable with Product | Stakeholders |
| Source schema discovery | Consulted/coordinates | Data/Integration Engineer |
| Field mapping meaning | Responsible | Data Engineer, source owner |
| Technical extraction design | Consulted | Integration Engineer |
| UI behavior and AC | Responsible with Product | Dev, QA, Design |
| Test execution | Consulted/acceptance support | QA |
| Deployment/monitoring | Informed/validation | Engineering/Data/Ops |

Confirm the team's actual operating model before assigning named people.

## 8. Language conventions

- Prefer `brand` or `customer` according to Conative context; avoid `merchant` unless the audience uses it.
- Translate jargon where possible, but preserve API field names exactly.
- Use `trạng thái`, `nguồn dữ liệu`, `quy tắc`, `phạm vi`, `điều kiện`, `kết quả`.
- Avoid mixed-font or stylized Unicode. Use normal text.
- Avoid filler such as “như chúng ta đã biết,” “về cơ bản,” and repeated apologies.
- When the user asks “nói ngắn gọn,” give the conclusion in one to three short paragraphs.
