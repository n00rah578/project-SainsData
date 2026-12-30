import pandas as pd
import streamlit as st
from components.footer import render_footer
from components.navbar import render_navbar
from config.constants import CSS_PATH, PAGE_ICON, PAGE_TITLE
from state import init_session_state
from views import detail_view, explore_view, upload_csv_view


def load_css() -> None:
    if CSS_PATH.exists():
        css = CSS_PATH.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    init_session_state()
    load_css()
    render_navbar()

    df = pd.DataFrame(st.session_state.data_wisata)

    if st.session_state.selected_wisata is not None:
        detail_view.render(st.session_state.selected_wisata)
    elif st.session_state.page == "Unggah CSV":
        upload_csv_view.render()
    else:
        # Highest Rated, Travel Insights, dan Saved Places sementara memakai explore_view
        explore_view.render(df)

    render_footer()


if __name__ == "__main__":
    main()