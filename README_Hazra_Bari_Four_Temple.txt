HAZRA BARI FOUR TEMPLE — STREAMLIT APP

Package contents
- hazra_bari_four_temple.py : complete updated Streamlit app, based on the existing three-temple app
- lord_kartikeya.png        : new dedicated Kartikeya temple image
- requirements.txt         : Python dependencies

IMPORTANT: Keep the existing deity image files from your current project/repository in the same folder:
- maa_durga.png (optional; the app has an embedded Durga image fallback)
- mahadev_shiva.png (optional; the app has a Shiva fallback)
- ganesh_temple.jpg (optional; the app has a Ganesh fallback)

Run locally:
1. Extract all package files into your app folder.
2. Keep the existing image files listed above in that same folder.
3. Install dependencies: pip install -r requirements.txt
4. Run: streamlit run hazra_bari_four_temple.py

For Streamlit Community Cloud, upload the Python file, lord_kartikeya.png,
requirements.txt, and your existing project assets to the repository. Set the
app's Main file path to hazra_bari_four_temple.py (or rename this file to app.py
if your existing deployment is configured to use app.py).

DATABASE:
The existing app's PostgreSQL/Neon persistence is retained. Keep the existing
DATABASE_URL in Streamlit Secrets. Do not delete or recreate your database.

TIMEZONE: All temple schedules continue to use India Standard Time (IST).
