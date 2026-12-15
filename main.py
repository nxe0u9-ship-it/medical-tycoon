
import streamlit as st
from pathlib import Path
import base64
from html import escape

from game_unlock import is_takoyaki_cleared


# ==========================================
# 와글와글 포장마차 - 메인
# ==========================================

st.set_page_config(
    page_title="와글와글 포장마차",
    page_icon="🏮",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================
# 세션 초기화
# ==========================================

# 사용자가 게임에 입장했는지 여부를 저장하는 변수 초기화
if "game_entered" not in st.session_state:
    st.session_state.game_entered = False

# 페이지를 이동해도 사장님과 포장마차 이름이 유지되도록 저장
if "owner_name" not in st.session_state:
    st.session_state.owner_name = ""

if "stall_name" not in st.session_state:
    st.session_state.stall_name = ""

if "okonomi_test_unlock" not in st.session_state:
    st.session_state.okonomi_test_unlock = False


# ==========================================
# 이미지 불러오기
# ==========================================

ROOT = Path(__file__).resolve().parent

FESTIVAL_IMAGE_DIR = (
    ROOT / "assets" / "customers" / "festival"
)


# 첫 화면에 표시할 축제 손님 캐릭터 이미지를 불러오는 함수
def load_festival_customers():
    image_tags = []

    for number in range(1, 5):
        image_path = (
            FESTIVAL_IMAGE_DIR
            / f"festival_{number:02d}_happy.png"
        )

        if not image_path.is_file():
            continue

        encoded = base64.b64encode(
            image_path.read_bytes()
        ).decode("ascii")

        image_tags.append(
            f"""
            <img
                src="data:image/png;base64,{encoded}"
                alt="축제 손님 {number}"
                draggable="false"
            >
            """
        )

    return "\n".join(image_tags)


# ==========================================
# 페이지 이동
# ==========================================

#게임 입장 상태를 초기화하여 이름 입력 화면으로 돌아가는 함수
def return_home():
    # 처음 이름 입력 화면으로 이동
    st.session_state.game_entered = False
    st.switch_page(home_page)


# ==========================================
# 공통 스타일
# ==========================================

st.html("""
<style>

[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        180deg,
        #fff3dd 0%,
        #fbe1c2 60%,
        #f5ccab 100%
    );
}

[data-testid="stHeader"] {
    background: transparent;
    height: 2rem;
}

[data-testid="stSidebar"] {
    background: #fff7eb;
}

[data-testid="stSidebarUserContent"] {
    padding-top: 1rem;
}

.block-container {
    max-width: 1200px;
    padding-top: 0.75rem;
    padding-bottom: 0.5rem;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""")


# ==========================================
# 홈 화면
# ==========================================

#게임 입장 여부에 따라 이름 입력 화면과 메뉴 선택 화면을 구분하여 출력하는 함수
def render_home():

    cleared = is_takoyaki_cleared()

    unlocked = (
        cleared
        or st.session_state.okonomi_test_unlock
    )

    owner = escape(
        st.session_state.owner_name.strip()
    )

    stall = escape(
        st.session_state.stall_name.strip()
    )

    display_name = (
        f"{owner}의 {stall}"
        if owner and stall
        else "와글와글 포장마차"
    )

    # ======================================
    # 홈 화면 CSS
    # ======================================

    st.html(r"""
    <style>

    /* 공통 여백 */

    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0.5rem !important;
    }

    /* =====================================
       첫 시작 화면
    ===================================== */

    .hero {
        width: 100%;
        max-width: 750px;
        margin: 0 auto;

        padding: 10px 15px 8px;

        border: 5px solid #a85f3d;
        border-radius: 23px;

        text-align: center;

        background: linear-gradient(
            180deg,
            #6684b3 0%,
            #f3ada0 55%,
            #ffdc9e 100%
        );

        box-shadow: 0 5px #915637;
    }

    .hero-title {
        display: inline-block;

        margin: 0 auto 5px;
        padding: 6px 20px;

        background: #a84839;
        color: #fff2ca;

        border: 3px solid #ffe9ae;
        border-radius: 13px;

        font-size: clamp(
            22px,
            2.8vw,
            34px
        );

        font-weight: 900;
        line-height: 1.2;

        text-shadow: 2px 2px #6d332c;
        box-shadow: 0 3px #74372c;
    }

    .hero-subtitle {
        margin: 5px auto 7px;

        color: #69402d;

        font-size: 14px;
        font-weight: 900;
        line-height: 1.4;
    }

    /* =====================================
       포장마차 그림
    ===================================== */

    .stall {
        width: 75%;
        max-width: 500px;

        margin: 0 auto;

        overflow: hidden;

        background: #fff0ce;

        border: 4px solid #965537;
        border-radius: 17px;

        box-shadow: 0 4px #74442e;
    }

    .stall-roof {
        padding: 5px;

        background: repeating-linear-gradient(
            90deg,
            #c95045 0 55px,
            #ffe8c7 55px 110px
        );

        border-bottom: 3px solid #965537;

        font-size: 20px;
    }

    .stall-food {
        padding: 7px 10px;

        font-size: 36px;
        letter-spacing: 5px;
    }

    .stall-sign {
        padding: 5px;

        background: #8d4b32;
        color: #fff3d6;

        font-size: 12px;
        font-weight: 900;
    }

    /* =====================================
       손님 이미지
    ===================================== */

    .festival-customers {
        display: flex;
        align-items: flex-end;
        justify-content: center;

        gap: 12px;

        max-width: 450px;
        height: 70px;

        margin: 7px auto 0;
    }

    .festival-customers img {
        width: min(22%, 95px);
        height: 70px;

        object-fit: contain;
        object-position: center bottom;

        user-select: none;

        filter: drop-shadow(
            0 2px 2px rgba(0,0,0,.15)
        );
    }

    /* =====================================
       게임 정보
    ===================================== */

    .game-info {
        margin: 5px auto 4px;

        text-align: center;

        font-size: 12px;
        font-weight: 900;

        color: #855337;
    }

    /* =====================================
       이름 입력 영역
    ===================================== */

    .start-section-title {
        margin: 0 auto 4px;

        text-align: center;

        font-size: 16px;
        font-weight: 900;

        color: #944b31;
    }

    /* Streamlit form */

    [data-testid="stForm"] {
        padding: 10px 14px !important;

        border: 3px solid #d79f72 !important;
        border-radius: 16px !important;

        background: #fff8e9 !important;

        box-shadow: 0 3px #d1a07c;
    }

    [data-testid="stForm"] [data-testid="stTextInput"] {
        margin-bottom: 0 !important;
    }

    [data-testid="stForm"] label p {
        color: #814930 !important;
        font-size: 13px !important;
        font-weight: 900 !important;
    }

    [data-testid="stForm"] input {
        min-height: 36px !important;

        background: white !important;

        border: 2px solid #e1b78c !important;
        border-radius: 9px !important;

        font-size: 14px !important;
    }

    /* =====================================
       시작 버튼
    ===================================== */

    [data-testid="stFormSubmitButton"] button {
        min-height: 43px !important;

        background: linear-gradient(
            180deg,
            #ffb06e,
            #e5754b
        ) !important;

        color: white !important;

        border: 3px solid #ab542e !important;
        border-radius: 13px !important;

        font-size: 17px !important;
        font-weight: 900 !important;

        box-shadow: 0 3px #a05233 !important;
    }

    [data-testid="stFormSubmitButton"] button:hover {
        background: #f58c56 !important;
        transform: translateY(-1px);
    }

    /* 경고 메시지 */

    [data-testid="stAlert"] {
        padding: 7px 12px !important;
        border-radius: 10px !important;
    }

    [data-testid="stAlert"] p {
        font-size: 13px !important;
        font-weight: 800 !important;
    }

    /* =====================================
       게임 선택 로비
    ===================================== */

    .lobby {
        background: #fff7e7;

        border: 5px solid #d69b70;
        border-radius: 24px;

        text-align: center;
        padding: 23px 18px;

        box-shadow: 0 7px #aa7854;

        margin-bottom: 16px;
    }

    .lobby-title {
        color: #9a4b31;

        font-size: clamp(
            25px,
            3vw,
            34px
        );

        font-weight: 900;
        margin-bottom: 10px;
    }

    .lobby-description {
        color: #84543d;

        font-size: 16px;
        font-weight: 700;
        line-height: 1.8;
    }

    /* =====================================
       게임 선택 카드
    ===================================== */

    .st-key-card_taco button,
    .st-key-card_okonomi button,
    .st-key-card_decorate button {
        display: flex !important;
        flex-direction: column !important;

        align-items: center !important;
        justify-content: center !important;

        gap: 14px !important;

        width: 100% !important;
        min-height: 235px !important;

        padding: 20px 12px !important;

        border: 4px solid #e4b689 !important;
        border-radius: 24px !important;

        background: #fff8e9 !important;
        color: #995338 !important;

        box-shadow:
            0 5px 0 #d29b70 !important;

        transition:
            transform .15s ease,
            box-shadow .15s ease,
            background .15s ease;
    }

    .st-key-card_taco button p,
    .st-key-card_okonomi button p,
    .st-key-card_decorate button p {
        font-size: 23px !important;
        font-weight: 900 !important;

        color: #995338 !important;

        margin: 0 !important;
        line-height: 1.3 !important;
    }

    /* 게임 카드 이모지 */

    .st-key-card_taco button::before,
    .st-key-card_okonomi button::before,
    .st-key-card_decorate button::before {
        display: block;

        font-size: 57px;
        line-height: 1.2;
    }

    .st-key-card_taco button::before {
        content: "🐙";
    }

    .st-key-card_okonomi button::before {
        content: "🍳";
    }

    .st-key-card_decorate button::before {
        content: "🎨";
    }

    /* 카드 설명 */

    .st-key-card_taco button::after,
    .st-key-card_okonomi button::after,
    .st-key-card_decorate button::after {
        display: block;

        font-size: 13px;
        line-height: 1.7;
        font-weight: 800;

        color: #976443;

        white-space: pre-line;
        text-align: center;
    }

    .st-key-card_taco button::after {
        content:
            "주문을 받고 빠르게 구워\A손님에게 서빙하세요!";
    }

    .st-key-card_okonomi button::after {
        content:
            "반죽을 굽고 뒤집어\A주문을 완성하세요!";
    }

    .st-key-card_decorate button::after {
        content:
            "나만의 포장마차를\A원하는 스타일로 꾸며 보세요!";
    }

    /* 카드에 마우스를 올렸을 때 */

    .st-key-card_taco button:hover,
    .st-key-card_okonomi button:not(:disabled):hover,
    .st-key-card_decorate button:hover {
        background: #fff0d7 !important;
        border-color: #d9905a !important;

        transform: translateY(-5px);

        box-shadow:
            0 10px 0 #c68b61 !important;
    }

    /* 잠긴 오코노미야끼 */

    .st-key-card_okonomi button:disabled {
        background: #e8e2dc !important;

        border-color: #c8bcb1 !important;

        box-shadow:
            0 5px 0 #b8aaa0 !important;

        opacity: .75 !important;
        cursor: not-allowed !important;
    }

    .st-key-card_okonomi button:disabled p {
        color: #87796d !important;
    }

    .st-key-card_okonomi button:disabled::after {
        content:
            "🔒 타코야끼 5레벨을\A클리어하면 열립니다!";

        color: #87796d;
    }

    /* =====================================
       높이가 낮은 화면
    ===================================== */

    @media (max-height: 750px) {

        .block-container {
            padding-top: 0.1rem !important;
        }

        .hero {
            padding: 5px 10px;
        }

        .hero-title {
            font-size: 23px;
            padding: 4px 12px;
        }

        .hero-subtitle {
            margin: 3px auto;
            font-size: 12px;
        }

        .stall {
            max-width: 420px;
        }

        .stall-roof {
            padding: 2px;
            font-size: 15px;
        }

        .stall-food {
            padding: 4px;
            font-size: 29px;
        }

        .stall-sign {
            padding: 3px;
            font-size: 10px;
        }

        .festival-customers {
            height: 50px;
            margin-top: 4px;
        }

        .festival-customers img {
            height: 50px;
        }

        .game-info {
            margin: 2px auto;
        }

        [data-testid="stForm"] {
            padding: 5px 10px !important;
        }

        [data-testid="stFormSubmitButton"] button {
            min-height: 36px !important;
        }
    }

    /* =====================================
       모바일 화면
    ===================================== */

    @media (max-width: 700px) {

        .block-container {
            padding-left: .5rem !important;
            padding-right: .5rem !important;
        }

        .hero {
            padding: 7px;
        }

        .hero-title {
            font-size: 21px;
        }

        .stall {
            width: 90%;
        }

        .stall-food {
            font-size: 29px;
            letter-spacing: 2px;
        }

        .festival-customers {
            gap: 5px;
        }

        [data-testid="stForm"] {
            padding: 7px !important;
        }

        .st-key-card_taco button,
        .st-key-card_okonomi button,
        .st-key-card_decorate button {
            min-height: 185px !important;
        }
    }

    </style>
    """)

    # ======================================
    # 이름 입력 첫 화면
    # ======================================
    if st.session_state.game_entered:
        st.html("""
        <style>
        .block-container {
            margin-top: max(0px, calc(50dvh - 320px)) !important;
        }
        </style>
        """)
        
    if not st.session_state.game_entered:

        # 첫 화면에서 사이드바 숨김
        st.html("""
        <div
            id="splash-screen-marker"
            style="display:none;"
        ></div>

        <style>
body:has(#splash-screen-marker) .block-container {
    margin-top: max(0px, calc(50dvh - 325px)) !important;
}
        body:has(#splash-screen-marker)
        [data-testid="stSidebar"],

        body:has(#splash-screen-marker)
        [data-testid="stSidebarCollapsedControl"],

        body:has(#splash-screen-marker)
        [data-testid="collapsedControl"] {
            display: none !important;
        }

        </style>
        """)

        customer_markup = load_festival_customers()

        # 포장마차 그림
        st.html(f"""
        <div class="hero">

            <div class="hero-title">
                🏮 와글와글 포장마차 🏮
            </div>

            <div class="hero-subtitle">
                손님이 몰려온다!
                5레벨까지 살아남아라!
            </div>

            <div class="stall">

                <div class="stall-roof">
                    🏮 🍡 🏮
                </div>

                <div class="stall-food">
                    🐙 🍳 🍥 🥢
                </div>

                <div class="stall-sign">
                    주문 폭주! 타임어택 요리 대작전
                </div>

            </div>

            <div class="festival-customers">
                {customer_markup}
            </div>

        </div>
        """)

        st.html("""
        <div class="game-info">
            ❤️ 목숨 3개
            &nbsp; · &nbsp;
            ⭐ 5레벨 도전
            &nbsp; · &nbsp;
            🍳 2가지 요리
        </div>

        <div class="start-section-title">
            🏮 나만의 포장마차 만들기
        </div>
        """)

        # ==================================
        # 입력칸을 한 줄에 배치
        # ==================================

        left, center, right = st.columns(
            [1, 3, 1]
        )

        with center:

            with st.form("game_start_form"):

                name_col, stall_col = st.columns(
                    2,
                    gap="small"
                )

                with name_col:
                    owner_input = st.text_input(
                        "사장님 이름",
                        value=st.session_state.owner_name,
                        placeholder="예: 나을",
                        max_chars=12,
                    )

                with stall_col:
                    stall_input = st.text_input(
                        "포장마차 이름",
                        value=st.session_state.stall_name,
                        placeholder="예: 와글와글 포장마차",
                        max_chars=24,
                    )

                submitted = st.form_submit_button(
                    "🎮 게임 시작하기",
                    use_container_width=True,
                )

            # ==================================
            # 입력 확인 및 경고
            # ==================================

            if submitted:

                owner_name = owner_input.strip()
                stall_name = stall_input.strip()

                if not owner_name or not stall_name:

                    st.warning(
                        "⚠️ 사장님 이름과 포장마차 이름을 "
                        "모두 입력해 주세요!"
                    )

                else:

                    st.session_state.owner_name = (
                        owner_name
                    )

                    st.session_state.stall_name = (
                        stall_name
                    )

                    st.session_state.game_entered = True

                    # 한 번만 누르면 로비 이동
                    st.rerun()

    # ======================================
    # 게임 선택 홈 화면
    # ======================================

    else:

        if st.session_state.okonomi_test_unlock:

            status_text = (
                "🧪 테스트용 잠금 해제 활성화! "
                "오코노미야끼에 바로 입장할 수 있어요."
            )

        elif cleared:

            status_text = (
                "🎉 타코야끼 클리어! "
                "오코노미야끼 가게가 열렸어요!"
            )

        else:

            status_text = (
                "🔒 타코야끼 5레벨을 클리어하면 "
                "오코노미야끼 가게가 열립니다!"
            )

        st.html(f"""
        <div class="lobby">

            <div class="lobby-title">
                🏮 {display_name} 🏮
            </div>

            <div class="lobby-description">
                어서 오세요!<br>
                오늘은 어떤 가게를 운영해 볼까요?<br><br>
                플레이할 메뉴를 선택해 주세요!
            </div>

        </div>
        """)

        col1, col2, col3 = st.columns(
            3,
            gap="medium"
        )

        with col1:

            if st.button(
                "타코야끼",
                key="card_taco",
                use_container_width=True,
            ):
                st.switch_page(taco_page)

        with col2:

            if st.button(
                "오코노미야끼",
                key="card_okonomi",
                disabled=not unlocked,
                use_container_width=True,
            ):
                st.switch_page(okonomi_page)

        with col3:

            if st.button(
                "배경 꾸미기",
                key="card_decorate",
                use_container_width=True,
            ):
                st.switch_page(decorate_page)

        st.html("""
        <div class="game-info">
            ❤️ 목숨 3개 · ⭐ 5레벨 도전
        </div>
        """)

        st.info(status_text)


# ==========================================
# 페이지 등록
# ==========================================

home_page = st.Page(
    render_home,
    title="홈",
    icon="🏠",
    default=True,
)

taco_page = st.Page(
    "pages/1_🐙_타코야끼.py",
    title="타코야끼",
    icon="🐙",
)

okonomi_page = st.Page(
    "pages/2_🍳_오코노미야끼.py",
    title="오코노미야끼",
    icon="🍳",
)

decorate_page = st.Page(
    "pages/3_🎨_배경_꾸미기.py",
    title="배경 꾸미기",
    icon="🎨",
)


# ==========================================
# 페이지 이동 설정
# ==========================================

#각 페이지를 하나의 프로그램으로 연결하고 현재 실행할 페이지를 결정
pg = st.navigation(
    [
        home_page,
        taco_page,
        okonomi_page,
        decorate_page,
    ],
    position="hidden",
)


# ==========================================
# 세션 초기화 시 첫 화면으로 이동
# ==========================================

# 새로고침 등으로 이름 정보가 사라졌다면
# 게임 페이지 대신 이름 입력 화면으로 이동

if (
    not st.session_state.owner_name.strip()
    or not st.session_state.stall_name.strip()
):

    st.session_state.game_entered = False

    if pg.url_path != home_page.url_path:
        st.switch_page(home_page)


# ==========================================
# 사이드바
# ==========================================

with st.sidebar:

    owner_name = st.session_state.owner_name.strip()
    stall_name = st.session_state.stall_name.strip()

    sidebar_name = (
        f"{owner_name}의 {stall_name}"
        if owner_name and stall_name
        else "와글와글 포장마차"
    )

    st.title(f"🏮 {sidebar_name}")

    st.caption("원하는 메뉴를 선택해 주세요!")

    st.divider()

    st.page_link(
        home_page,
        label="홈",
        use_container_width=True,
    )

    st.page_link(
        taco_page,
        label="타코야끼",
        use_container_width=True,
    )

    # 오코노미야끼 잠금 상태
    okonomi_unlocked = (
        is_takoyaki_cleared()
        or st.session_state.okonomi_test_unlock
    )

    st.page_link(
        okonomi_page,
        label=(
            "오코노미야끼"
            if okonomi_unlocked
            else "오코노미야끼 🔒"
        ),
        disabled=not okonomi_unlocked,
        use_container_width=True,
    )

    st.page_link(
        decorate_page,
        label="배경 꾸미기",
        use_container_width=True,
    )

    st.divider()

    if st.button(
        "🏠 처음 화면으로",
        use_container_width=True,
    ):
        return_home()

    st.divider()

    # ======================================
    # 테스트용 잠금 해제
    # ======================================

    st.toggle(
        "🧪 오코노미야끼 테스트용 잠금 해제",
        key="okonomi_test_unlock",
        help=(
            "타코야끼를 클리어하지 않아도 "
            "오코노미야끼를 플레이할 수 있어요."
        ),
    )

    if st.session_state.okonomi_test_unlock:
        st.caption(
            "🟢 테스트용 잠금 해제 ON"
        )
    else:
        st.caption(
            "🔒 테스트용 잠금 해제 OFF"
        )


# ==========================================
# 페이지 실행
# ==========================================

if (
    pg.url_path == okonomi_page.url_path
    and not (
        is_takoyaki_cleared()
        or st.session_state.okonomi_test_unlock
    )
):

    st.warning(
        "🔒 오코노미야끼 가게는 아직 잠겨 있어요!"
    )

    st.info(
        "사이드바에서 테스트용 잠금 해제를 "
        "활성화하거나, 타코야끼 5레벨을 "
        "클리어하면 플레이할 수 있어요."
    )

    st.page_link(
        taco_page,
        label="타코야끼 도전하기",
    )

else:

    pg.run()
