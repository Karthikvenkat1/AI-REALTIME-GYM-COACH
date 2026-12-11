
import os
import streamlit as st
import base64


def load_css(file_path):
    """Load external CSS file into Streamlit."""

    if not os.path.exists(file_path):
        return

    with open(file_path, "r", encoding="utf-8") as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


def inject_local_font(font_path, font_name):
    """Load a local font and inject it into Streamlit."""

    if not os.path.exists(font_path):
        return

    with open(font_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")

    ext = os.path.splitext(font_path)[1].lstrip(".").lower()

    font_formats = {
        "otf": ("opentype", "font/otf"),
        "ttf": ("truetype", "font/ttf"),
        "woff": ("woff", "font/woff"),
        "woff2": ("woff2", "font/woff2")
    }

    fmt, mime = font_formats.get(
        ext,
        ("opentype", "font/otf")
    )

    st.markdown(
        f"""
        <style>
        @font-face {{
            font-family: '{font_name}';
            src: url('data:{mime};base64,{encoded}') format('{fmt}');
            font-weight: 100 900;
            font-style: normal;
        }}

        html, body, [class*="st-"] {{
            font-family: '{font_name}', sans-serif;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


def inject_webrtc_styles():
    """Apply custom styling to webcam/video elements."""

    st.markdown(
        """
        <style>
        .stVideo {
            border-radius: 12px;
            overflow: hidden;
        }

        video {
            border-radius: 12px;
            object-fit: cover;
            width: 100%;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
