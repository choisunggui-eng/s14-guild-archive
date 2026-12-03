import json
import re
import urllib.request
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="S14 길드전 사계 공략",
    page_icon="⚔️",
    layout="centered",
)

st.markdown(
    '''
    <style>
    .block-container {
        padding-top: 2.8rem;
        padding-bottom: 2.6rem;
        max-width: 720px;
    }

    /* 상단 다크 헤더 */
    .archive-header {
        background: linear-gradient(135deg, #111317 0%, #1d2026 100%);
        color: #ffffff;
        padding: 1.15rem 1.3rem;
        border-radius: 16px;
        margin-bottom: 0.9rem;
        border: 1px solid #2b2f38;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12);
    }
    .header-meta-row {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 0.45rem;
        flex-wrap: wrap;
    }
    .season-pill {
        background-color: #f97316;
        color: #ffffff;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.04em;
        padding: 2px 8px;
        border-radius: 6px;
        text-transform: uppercase;
    }
    .update-pill {
        color: #cbd5e1;
        font-size: 0.78rem;
        font-weight: 600;
    }
    .archive-title {
        font-size: 1.4rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        margin: 0;
        line-height: 1.35;
        color: #ffffff;
    }
    .archive-sub {
        font-size: 0.84rem;
        color: #94a3b8;
        margin-top: 0.25rem;
    }

    /* 최상단 탭 스타일 라디오 (PC/모바일 한 줄 고정) */
    div[data-testid="stRadio"] > div[role="radiogroup"] {
        display: flex !important;
        flex-direction: row !important;
        align-items: stretch !important;
        border-bottom: 2px solid #e2e8f0;
        margin-bottom: 0.9rem;
        width: 100%;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label {
        flex: 1 1 0 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        white-space: nowrap !important;
        background-color: transparent !important;
        border: none !important;
        border-bottom: 3px solid transparent !important;
        border-radius: 0 !important;
        padding: 0.65rem 0.6rem !important;
        margin: 0 !important;
        font-size: 0.96rem !important;
        font-weight: 700 !important;
        color: #64748b !important;
        cursor: pointer;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
        display: none !important;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {
        color: #0f172a !important;
        font-weight: 800 !important;
        border-bottom: 3px solid #0f172a !important;
    }

    /* 검색 및 빠른 검색 그룹 박스 */
    div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div > div.filter-box-marker) {
        background-color: #ffffff;
        border: 1.5px solid #e2e8f0 !important;
        border-radius: 16px !important;
        padding: 0.9rem 1rem !important;
        margin-bottom: 0.75rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .quick-label {
        font-size: 0.78rem;
        font-weight: 700;
        color: #64748b;
        white-space: nowrap;
        padding-top: 0.45rem;
    }
    .summary-left {
        font-size: 0.85rem;
        font-weight: 700;
        color: #475569;
        white-space: nowrap;
        padding-top: 0.5rem;
    }

    /* 날짜 섹션 헤더 */
    .date-section-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 1.2rem 0 0.65rem 0;
        padding: 0.58rem 0.9rem;
        background: linear-gradient(90deg, #1e293b 0%, #334155 100%);
        color: #ffffff;
        border-radius: 10px;
        font-weight: 800;
        font-size: 1rem;
        letter-spacing: -0.01em;
    }

    /* 공략 카드 스타일 */
    div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div > div.strategy-card-marker) {
        background-color: #ffffff;
        border: 1.5px solid #e2e8f0 !important;
        border-radius: 14px !important;
        padding: 0.9rem 1rem 0.85rem 1rem !important;
        margin-bottom: 0.85rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
    }

    /* 카드 상단 배지 및 제목 */
    .card-top-row {
        display: flex;
        align-items: center;
        flex-wrap: wrap;
        gap: 6px;
        margin-bottom: 0.5rem;
    }
    .badge-core {
        background-color: #fee2e2;
        color: #dc2626;
        border: 1px solid #fca5a5;
        font-size: 0.76rem;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        white-space: nowrap;
    }
    .badge-tower {
        background-color: #dbeafe;
        color: #1d4ed8;
        border: 1px solid #93c5fd;
        font-size: 0.76rem;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        white-space: nowrap;
    }
    .badge-default {
        background-color: #f1f5f9;
        color: #334155;
        font-size: 0.76rem;
        font-weight: 700;
        padding: 2px 9px;
        border-radius: 999px;
        white-space: nowrap;
    }
    .badge-date {
        background-color: #f1f5f9;
        color: #475569;
        border: 1px solid #cbd5e1;
        font-size: 0.76rem;
        font-weight: 700;
        padding: 2px 9px;
        border-radius: 999px;
        white-space: nowrap;
    }
    .card-title-text {
        font-size: 1.05rem;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.48;
        letter-spacing: -0.015em;
        margin-bottom: 0.65rem;
        word-break: keep-all;
    }

    /* 썸네일 16:9 비율 고정 */
    div[data-testid="stImage"] img {
        width: 100% !important;
        aspect-ratio: 16 / 9;
        object-fit: cover;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
    }

    /* VIDEO 버튼 우측 정렬 */
    div[data-testid="stLinkButton"] {
        display: flex !important;
        justify-content: flex-end !important;
        margin-top: 0.45rem;
        margin-bottom: 0.35rem;
    }
    div[data-testid="stLinkButton"] a {
        width: auto !important;
        min-width: 112px;
        padding: 0.42rem 1rem;
        justify-content: center;
        font-weight: 800;
        border-radius: 10px;
        min-height: 2.35rem;
        white-space: nowrap;
    }

    /* 길드원 메모 영역 스타일 */
    .memo-item {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 0.55rem 0.75rem;
        margin-bottom: 0.45rem;
        font-size: 0.88rem;
        line-height: 1.45;
        color: #1e293b;
        word-break: keep-all;
    }
    .memo-meta {
        font-size: 0.76rem;
        color: #64748b;
        margin-bottom: 0.2rem;
    }
    .memo-nick {
        font-weight: 800;
        color: #0f172a;
    }

    /* 퀵 키워드 / 검색 / 초기화 버튼 스타일 */
    div[data-testid="stButton"] button {
        border-radius: 999px !important;
        font-size: 0.78rem !important;
        font-weight: 700 !important;
        padding: 0.22rem 0.65rem !important;
        min-height: 2rem !important;
        white-space: nowrap !important;
    }
    div[data-testid="stButton"] button p {
        white-space: nowrap !important;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-top: 2.4rem;
            padding-left: 0.7rem;
            padding-right: 0.7rem;
        }
        .archive-title {
            font-size: 1.22rem;
        }
        div[data-testid="stRadio"] > div[role="radiogroup"] > label {
            font-size: 0.88rem !important;
            padding: 0.6rem 0.35rem !important;
        }
        .card-title-text {
            font-size: 0.98rem;
        }
        div[data-testid="stLinkButton"] a {
            min-width: 104px;
            padding: 0.38rem 0.88rem;
        }
    }
    </style>
    ''',
    unsafe_allow_html=True,
)

SHEET_URL = "https://docs.google.com/spreadsheets/d/145aySTpsARc4M__VD0ve9FaO0h-EK3nE27aWF-uI4Ww/edit?gid=0#gid=0"
QUICK_KEYWORDS = ["오렌", "중재", "혼돈", "전방", "후방", "카산", "드라쿠스"]
MEMO_WEBAPP_URL = st.secrets.get("MEMO_WEBAPP_URL", "").strip()


def to_csv_url(sheet_url: str) -> str:
    match = re.search(r"/spreadsheets/d/([a-zA-Z0-9_-]+)", sheet_url.strip())
    if match:
        sheet_id = match.group(1)
        return f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"
    return sheet_url.strip()


def extract_drive_id(url: str) -> str:
    if not isinstance(url, str):
        return ""
    patterns = [
        r"/file/d/([a-zA-Z0-9_-]+)",
        r"id=([a-zA-Z0-9_-]+)",
        r"/d/([a-zA-Z0-9_-]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return ""


def get_thumbnail_url(thumb_link: str) -> str:
    clean_thumb = thumb_link.strip() if isinstance(thumb_link, str) else ""
    if not clean_thumb:
        return ""
    file_id = extract_drive_id(clean_thumb)
    if file_id:
        return f"https://drive.google.com/thumbnail?id={file_id}&sz=w800"
    return ""


def parse_date_info(title: str) -> tuple[tuple[int, int, int], str]:
    text = str(title or "").strip()
    match = re.search(r"(\d{1,2})[./](\d{1,2})", text)
    if match:
        month = int(match.group(1))
        day = int(match.group(2))
        if 1 <= month <= 12 and 1 <= day <= 31:
            label = f"{month:02d}.{day:02d}"
            return (1, month, day), label
    return (0, 0, 0), "날짜 미표기"


def render_category_badge(cat: str) -> str:
    clean = str(cat or "").strip()
    if clean == "핵심":
        return '<span class="badge-core">핵심</span>'
    if clean == "방어탑":
        return '<span class="badge-tower">방어탑</span>'
    if clean:
        return f'<span class="badge-default">{clean}</span>'
    return ""


if "search_keyword" not in st.session_state:
    st.session_state.search_keyword = ""
if "selected_tab_key" not in st.session_state:
    st.session_state.selected_tab_key = "전체"


def set_keyword(kw: str) -> None:
    st.session_state.search_keyword = "" if st.session_state.search_keyword == kw else kw


def reset_all() -> None:
    st.session_state.search_keyword = ""
    st.session_state.selected_tab_key = "전체"
    st.session_state.sort_order = "최신순"
    st.session_state.period_select = "전체"


@st.cache_data(ttl=300)
def load_sheet_data(url: str) -> pd.DataFrame:
    return pd.read_csv(to_csv_url(url))


@st.cache_data(ttl=5)
def load_memos_from_webapp(webapp_url: str) -> list[dict]:
    if not webapp_url:
        return []
    try:
        req = urllib.request.Request(webapp_url, method="GET")
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("ok"):
                return data.get("memos", [])
    except Exception:
        pass
    return []


def post_memo_to_webapp(webapp_url: str, video_id: str, nickname: str, comment: str) -> bool:
    if not webapp_url:
        return False
    try:
        payload = json.dumps(
            {
                "video_id": video_id,
                "nickname": nickname,
                "comment": comment,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            webapp_url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            return bool(res.get("ok"))
    except Exception:
        return False


def render_memo_box(video_key: str, widget_idx: int, all_memos: list[dict]) -> None:
    item_memos = [
        m for m in all_memos if str(m.get("video_id", "")).strip() == str(video_key).strip()
    ]
    count = len(item_memos)

    with st.expander(f"💬 길드원 메모 ({count})", expanded=False):
        if count == 0:
            st.caption("아직 등록된 메모가 없습니다. 첫 공략 팁을 남겨보세요!")
        else:
            for m in item_memos:
                nick = str(m.get("nickname", "")).strip() or "길드원"
                text = str(m.get("comment", "")).strip()
                created = str(m.get("created_at", "")).strip()
                st.markdown(
                    f'<div class="memo-item">'
                    f'<div class="memo-meta"><span class="memo-nick">{nick}</span> · {created}</div>'
                    f'<div>{text}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

        if not MEMO_WEBAPP_URL:
            st.caption("※ Streamlit Secrets에 MEMO_WEBAPP_URL을 등록하면 메모 작성이 활성화됩니다.")
            return

        with st.form(key=f"memo_form_{video_key}_{widget_idx}", clear_on_submit=True):
            c1, c2 = st.columns([1.2, 2.8])
            with c1:
                nick_input = st.text_input(
                    "닉네임",
                    placeholder="닉네임",
                    label_visibility="collapsed",
                )
            with c2:
                comment_input = st.text_input(
                    "메모 내용",
                    placeholder="공략 팁 · 스펙 메모 남기기",
                    label_visibility="collapsed",
                )
            submitted = st.form_submit_button("메모 등록", use_container_width=True)

            if submitted:
                if not comment_input.strip():
                    st.warning("메모 내용을 입력해 주세요.")
                else:
                    ok = post_memo_to_webapp(
                        MEMO_WEBAPP_URL,
                        str(video_key).strip(),
                        nick_input.strip() or "길드원",
                        comment_input.strip(),
                    )
                    if ok:
                        load_memos_from_webapp.clear()
                        st.rerun()
                    else:
                        st.error("메모 저장에 실패했습니다. 웹 앱 배포 권한을 확인해 주세요.")


df = load_sheet_data(SHEET_URL)
all_memos = load_memos_from_webapp(MEMO_WEBAPP_URL)

for col in ["공략제목", "썸네일링크", "드라이브영상링크", "구분"]:
    if col not in df.columns:
        df[col] = ""
df = df.fillna("")
df = df[df["드라이브영상링크"].astype(str).str.strip() != ""].copy()

parsed = df["공략제목"].apply(parse_date_info)
df["_orig_idx"] = range(len(df))
df["_date_key"] = [item[0] for item in parsed]
df["_date_label"] = [item[1] for item in parsed]

valid_dates = [d for d in df["_date_label"].unique() if d != "날짜 미표기"]
latest_date_str = (
    sorted(valid_dates, key=lambda x: tuple(map(int, x.split("."))), reverse=True)[0]
    if valid_dates
    else "최신"
)

st.markdown(
    f'''
    <div class="archive-header">
        <div class="header-meta-row">
            <span class="season-pill">SEASON 14</span>
            <span class="update-pill">• {latest_date_str} 업데이트</span>
        </div>
        <div class="archive-title">⚔️ 길드전 사계 공략</div>
        <div class="archive-sub">핵심 · 방어탑 공략 모음</div>
    </div>
    ''',
    unsafe_allow_html=True,
)

total_cnt = len(df)
core_cnt = int((df["구분"].astype(str).str.strip() == "핵심").sum())
tower_cnt = int((df["구분"].astype(str).str.strip() == "방어탑").sum())

tab_labels = {
    "전체": f"전체  {total_cnt}",
    "핵심": f"핵심  {core_cnt}",
    "방어탑": f"방어탑  {tower_cnt}",
}
label_to_key = {v: k for k, v in tab_labels.items()}

chosen_tab_label = st.radio(
    "구분 탭",
    options=list(tab_labels.values()),
    index=list(tab_labels.keys()).index(st.session_state.selected_tab_key),
    horizontal=True,
    label_visibility="collapsed",
    key="category_tabs_radio",
)
active_category = label_to_key[chosen_tab_label]
st.session_state.selected_tab_key = active_category

# 검색 및 빠른 검색 박스
with st.container(border=True):
    st.markdown('<div class="filter-box-marker"></div>', unsafe_allow_html=True)

    s_col1, s_col2, s_col3 = st.columns([5.2, 1.15, 0.75])
    with s_col1:
        keyword = st.text_input(
            "검색",
            placeholder="영웅명 · 위치 검색",
            label_visibility="collapsed",
            key="search_keyword",
        )
    with s_col2:
        st.button("검색", key="search_submit_btn", use_container_width=True)
    with s_col3:
        st.button("↻", key="reset_btn", on_click=reset_all, use_container_width=True)

    st.markdown(
        '<div class="quick-label" style="padding-top:0.25rem; margin-bottom:0.35rem;">빠른 검색</div>',
        unsafe_allow_html=True,
    )
    q_cols = st.columns(len(QUICK_KEYWORDS))
    for idx, kw in enumerate(QUICK_KEYWORDS):
        is_active = st.session_state.search_keyword.strip() == kw
        q_cols[idx].button(
            f"✓ {kw}" if is_active else kw,
            key=f"quick_{kw}",
            on_click=set_keyword,
            args=(kw,),
            use_container_width=True,
        )

# 구분 및 검색어 적용 후 기간(날짜) 목록 구성
filtered = df.copy()
if active_category != "전체":
    filtered = filtered[filtered["구분"].astype(str).str.strip() == active_category]
if keyword.strip():
    filtered = filtered[
        filtered["공략제목"].astype(str).str.contains(keyword.strip(), case=False, na=False)
    ]

date_entries = (
    filtered[["_date_key", "_date_label"]]
    .drop_duplicates()
    .sort_values(by="_date_key", ascending=False)
)
registered_dates = [
    row["_date_label"]
    for _, row in date_entries.iterrows()
    if row["_date_label"] != "날짜 미표기"
]
has_unlabeled = any(row["_date_label"] == "날짜 미표기" for _, row in date_entries.iterrows())

period_options = ["전체"] + registered_dates + (["날짜 미표기"] if has_unlabeled else [])
if "period_select" not in st.session_state or st.session_state.period_select not in period_options:
    st.session_state.period_select = "전체"

# 요약 줄(좌) + 정렬/기간 드롭다운(우)
m_col1, m_col2, m_col3 = st.columns([2.2, 1.15, 1.15])
with m_col2:
    sort_order = st.selectbox(
        "정렬 기준",
        ["최신순", "오래된순"],
        label_visibility="collapsed",
        key="sort_order",
    )
with m_col3:
    selected_period = st.selectbox(
        "기간 선택",
        options=period_options,
        format_func=lambda x: "전체" if x == "전체" else x,
        label_visibility="collapsed",
        key="period_select",
    )

if selected_period != "전체":
    filtered = filtered[filtered["_date_label"] == selected_period]

with m_col1:
    st.markdown(
        f'<div class="summary-left">{len(filtered)}개 · {active_category} · {sort_order}</div>',
        unsafe_allow_html=True,
    )

is_latest_first = sort_order == "최신순"
filtered = filtered.sort_values(
    by=["_date_key", "_orig_idx"],
    ascending=[not is_latest_first, not is_latest_first],
).drop(columns=["_orig_idx", "_date_key"])

if len(filtered) == 0:
    st.info("선택한 조건에 맞는 공략이 없습니다. 검색어, 구분 탭 또는 기간을 바꿔보세요.")
else:
    current_date_section = None
    for row_idx, (_, row) in enumerate(filtered.iterrows()):
        title = str(row["공략제목"]).strip()
        cat = str(row["구분"]).strip()
        date_label = str(row["_date_label"]).strip()
        video_url = str(row["드라이브영상링크"]).strip()
        thumb_url = get_thumbnail_url(str(row["썸네일링크"]))
        video_key = extract_drive_id(video_url) or title

        if date_label != current_date_section:
            current_date_section = date_label
            section_text = (
                f"📅 {date_label} 공략" if date_label != "날짜 미표기" else "📁 기타 공략"
            )
            st.markdown(
                f'<div class="date-section-header"><span>{section_text}</span></div>',
                unsafe_allow_html=True,
            )

        with st.container(border=True):
            st.markdown('<div class="strategy-card-marker"></div>', unsafe_allow_html=True)
            cat_badge_html = render_category_badge(cat)
            date_badge_html = (
                f'<span class="badge-date">{date_label}</span>'
                if date_label != "날짜 미표기"
                else ""
            )
            st.markdown(
                f'<div class="card-top-row">{cat_badge_html}{date_badge_html}</div>'
                f'<div class="card-title-text">{title}</div>',
                unsafe_allow_html=True,
            )

            if thumb_url:
                st.image(thumb_url, use_container_width=True)

            st.link_button("▶ VIDEO", video_url, type="primary")
            render_memo_box(video_key, row_idx, all_memos)
