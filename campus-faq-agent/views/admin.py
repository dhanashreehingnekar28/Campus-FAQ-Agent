import time
import streamlit as st
from auth import Limiter, SESSION_SECONDS, setting
from store import ALLOWED, Store, UploadError
from ui import header, plain


@st.cache_resource
def limiter():
    return Limiter()


header("Administrator dashboard", "Manage the documents the student assistant is allowed to use.")
logged_in = time.time() - st.session_state.get("admin_since", 0) < SESSION_SECONDS

if not logged_in:
    st.session_state.pop("admin_since", None)
    if not (setting("ADMIN_USERNAME") and setting("ADMIN_PASSWORD_HASH")):
        st.warning("Admin login is not configured. See README: set ADMIN_USERNAME and ADMIN_PASSWORD_HASH.")
        st.stop()
    with st.form("login"):
        user = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.form_submit_button("Sign in", type="primary"):
            ok, message = limiter().login(user, password)
            if ok:
                st.session_state["admin_since"] = time.time()
                st.rerun()
            st.error(message)
    st.stop()

if st.sidebar.button("Sign out", use_container_width=True):
    del st.session_state["admin_since"]
    st.rerun()

store = Store()
for kind, message in st.session_state.pop("flash", []):
    getattr(st, kind)(message)

docs = store.documents()
a, b, c, d_col = st.columns(4)
a.metric("Total documents", len(docs))
b.metric("Approved & ready", sum(d["status"] == "Ready" and d.get("approved", True) for d in docs))
c.metric("Searchable sections", sum(len(d["sections"]) for d in docs if d["status"] == "Ready" and d.get("approved", True)))
d_col.metric("Failed", sum(d["status"] == "Failed" for d in docs))

st.subheader("Upload documents")
st.caption("PDF, TXT or Markdown, up to 5 MB each. Upload only approved documents without personal data. "
           "On free cloud hosting, uploads can be lost on restart.")
with st.form("upload", clear_on_submit=True):
    files = st.file_uploader("Files", type=[e[1:] for e in sorted(ALLOWED)], accept_multiple_files=True)
    if st.form_submit_button("Upload and process", type="primary"):
        flash = []
        for f in files or []:
            try:
                d = store.add(f.name, f.getvalue())
                flash.append(("success", f"{plain(d['name'])}: processed (pending approval)") if d["status"] == "Ready"
                             else ("error", f"{plain(d['name'])}: {d['error']}"))
            except UploadError as e:
                flash.append(("error", f"{plain(f.name)}: {e}"))
        st.session_state["flash"] = flash or [("warning", "Choose at least one file.")]
        st.rerun()

st.subheader("Knowledge base")
if not docs:
    st.info("No documents. Students will receive \"I don't know\".")
for d in docs:
    is_approved = d.get("approved", True)
    approval_label = "Approved" if is_approved else "Pending approval"
    with st.container(border=True):
        left, right = st.columns([5, 1.5])
        left.markdown(f"**{plain(d['name'])}**")
        left.caption(f"{d['status']} · {approval_label} · {d['origin']} · {d['size'] / 1024:.1f} KB · "
                     f"{len(d['sections'])} sections · {d['uploaded']}")
        if d["error"]:
            left.error(d["error"])
        if d["sections"]:
            with left.expander("Preview extracted text"):
                preview = "\n\n---\n\n".join(f"**{plain(s['section'])}**\n\n{plain(s['text'])}" for s in d["sections"][:5])
                st.markdown(preview)
                if len(d["sections"]) > 5:
                    st.caption(f"Showing 5 of {len(d['sections'])} sections.")
        if d["origin"] == "Uploaded" and d["status"] == "Ready":
            btn_label = "Unapprove" if is_approved else "Approve"
            if right.button(btn_label, key="approve" + d["id"], use_container_width=True):
                store.set_approved(d["id"], not is_approved)
                st.session_state["flash"] = [("success", f"{'Approved' if not is_approved else 'Unapproved'} {plain(d['name'])}")]
                st.rerun()
        confirm = right.checkbox("Confirm", key="confirm" + d["id"])
        if right.button("Delete", key="delete" + d["id"], use_container_width=True):
            if confirm:
                store.delete(d["id"])
                st.session_state["flash"] = [("success", f"Removed {plain(d['name'])}")]
            else:
                st.session_state["flash"] = [("warning", "Tick Confirm before deleting.")]
            st.rerun()
if st.button("Restore built-in samples"):
    store.restore_builtin()
    st.rerun()
