import re
import streamlit as st

CSS = """<style>
.hero{background:linear-gradient(120deg,#0b2a4a,#1d5a96);color:#fff;padding:1.4rem 1.6rem;border-radius:14px;margin-bottom:1rem;box-shadow:0 4px 14px rgba(11,42,74,0.12)}
.hero h1{color:#fff;font-size:1.7rem;margin:0;padding:0}.hero p{margin:.3rem 0 0;opacity:.92}
.hero-badge{display:inline-block;margin-top:.6rem;padding:.2rem .65rem;background:rgba(255,255,255,0.16);border:1px solid rgba(255,255,255,0.28);border-radius:999px;font-size:.78rem;color:#fff}
.verified-badge{display:inline-block;padding:.18rem .6rem;background:#e8f4fd;color:#0b4f8a;border:1px solid #b6daf7;border-radius:999px;font-size:.78rem;font-weight:600;margin-bottom:.45rem}
.refusal-note{padding:.6rem .85rem;background:#f8fafc;border-left:3px solid #64748b;border-radius:6px;font-size:.88rem;color:#334155;margin-top:.45rem}
</style>"""


def header(title, subtitle, badge="Approved department documents only"):
    badge_html = f'<div class="hero-badge">{badge}</div>' if badge else ""
    st.markdown(CSS + f'<div class="hero"><h1>🎓 {title}</h1><p>{subtitle}</p>{badge_html}</div>', unsafe_allow_html=True)


def plain(text):
    """Escape document text so it is shown literally (no links, images or HTML)."""
    return re.sub(r"([\\`*_{}\[\]()<>#+\-.!|~$:])", r"\\\1", text).replace("\n", "  \n")
