import streamlit as st
from config.constants import MENU_OPTIONS
from state import navigate_to


def render_navbar() -> None:
    c_brand, c_nav, c_right = st.columns([1.2, 5.5, 1.9])

    with c_brand:
        st.markdown('<div class="nav-brand">DestinaWise</div>', unsafe_allow_html=True)

    with c_nav:
        pilihan_menu = st.pills(
            "Navigasi",
            MENU_OPTIONS,
            default=st.session_state.page,
            label_visibility="collapsed",
        )
        if pilihan_menu and pilihan_menu != st.session_state.page:
            navigate_to(pilihan_menu)

    with c_right:
        st.markdown(
            """
            <div class="nav-right">
                <div class="nav-search"><span>🔍</span></div>
                <div class="nav-currency">🌐 IDR (Rp)</div>
                <div title="Saved Places">
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24"
                         fill="none" stroke="#063B2C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path>
                    </svg>
                </div>
                <div class="nav-profile">👤</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        "<hr style='margin-top:0.6rem; margin-bottom:1.5rem; border:none; border-top:1px solid #E2E8F0;'>",
        unsafe_allow_html=True,
    )