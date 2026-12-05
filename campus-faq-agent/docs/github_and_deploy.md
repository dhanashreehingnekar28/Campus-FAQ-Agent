# GitHub (PowerShell)
Create an empty repo `campus-faq-agent`, then:

    git init
    git add .
    git status          # secrets.toml and storage/ must NOT be listed
    git commit -m "Campus FAQ Agent v2"
    git branch -M main
    git remote add origin https://github.com/dhanashreehingnekar28/campus-faq-agent.git
    git push -u origin main

Already pushed v1? Copy the new files into that folder, then `git add -A; git commit -m "v2: admin portal and semantic search"; git push`.

# Streamlit Community Cloud
1. share.streamlit.io, sign in with GitHub, Create app: branch `main`, file `app.py`.
2. Advanced settings: Python 3.12. Secrets:

       ADMIN_USERNAME = "admin"
       ADMIN_PASSWORD_HASH = "your hash"

3. Deploy. Check the sidebar search mode and run the README checks.
4. Use a strong, unique password. Leave out `GEMINI_API_KEY` on a public demo unless you accept visitors using your quota.
5. Uploads are temporary there; commit lasting documents to `data/`.
