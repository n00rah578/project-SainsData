import streamlit as st


def render_footer() -> None:
    st.markdown(
        """
        <div class="footer">
            <div><strong style="color:#063B2C;">DestinaWise</strong> &nbsp;•&nbsp; Portal Informasi Tempat Wisata Indonesia</div>
            <div>© 2025 DestinaWise. Semua data wisata disajikan untuk referensi perjalanan.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )