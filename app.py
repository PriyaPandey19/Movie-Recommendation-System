import requests
import streamlit as st

# =============================
# CONFIG
# =============================
API_BASE = "https://movie-recommendation-system-nbat.onrender.com" or "http://127.0.0.1:8000"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

st.set_page_config(page_title="The Gilded Reel — Movie Recommender", page_icon="🎩", layout="wide")

# =============================
# STYLES — Art Deco / Golden Age Hollywood theme
# =============================
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Poiret+One&family=Jost:wght@400;500;600&display=swap');

:root {
    --black: #0E0D0B;
    --black-2: #171512;
    --surface: #1D1A15;
    --surface-2: #26221B;
    --gold: #C9A24A;
    --gold-bright: #E8C874;
    --cream: #EFE6D2;
    --cream-dim: #C9BFA9;
    --ink: #EFE6D2;
    --line: #3A3225;
    --radius: 2px;

    --c0: #C9A24A;
    --c1: #8FA084;
    --c2: #7C93A8;
    --c3: #B26A4E;
    --c4: #9A7FA0;
    --c0-soft: #2C2413;
    --c1-soft: #1D2419;
    --c2-soft: #171E24;
    --c3-soft: #241813;
    --c4-soft: #201822;
}

html, body, [class*="css"] {
    font-family: 'Jost', -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
}

.stApp {
    background:
        repeating-linear-gradient(135deg, rgba(201,162,74,0.035) 0px, rgba(201,162,74,0.035) 2px, transparent 2px, transparent 26px),
        radial-gradient(ellipse at 50% -10%, rgba(201,162,74,0.10), transparent 55%),
        var(--black);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

#MainMenu, footer, header {visibility: hidden;}

/* Keep each row of movie tiles on a single line — on narrow screens, scroll
   horizontally instead of letting columns wrap onto a new line, which breaks
   the intentional [1.7, 1, 1, 1, ...] bento width ratios. */
div[data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    overflow-x: auto;
    padding-bottom: 4px;
}
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
    min-width: 140px;
}

/* ---------- Marquee header ---------- */
.marquee-lights {
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
}

.marquee-box {
    background: var(--black-2);
    border: 1px solid var(--gold);
    border-radius: var(--radius);
    padding: 26px 20px 24px;
    margin-bottom: 1.8rem;
    position: relative;
}
.marquee-box::before {
    content: '';
    position: absolute;
    inset: 8px;
    border: 1px solid rgba(201,162,74,0.35);
    pointer-events: none;
}

.app-title {
    font-family: 'Cinzel', serif;
    font-weight: 600;
    font-size: 2.4rem;
    letter-spacing: 0.12em;
    color: var(--gold-bright);
    text-align: center;
    margin: 8px 0 8px;
    text-transform: uppercase;
}
.app-subtitle {
    font-family: 'Poiret One', sans-serif;
    color: var(--cream-dim);
    font-size: 1rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    text-align: center;
    margin-bottom: 6px;
}

hr, .stDivider {
    border-color: var(--line) !important;
}

/* ---------- Section headers ---------- */
.section-title {
    font-family: 'Cinzel', serif;
    font-weight: 600;
    font-size: 1.25rem;
    letter-spacing: 0.06em;
    color: var(--gold-bright);
    margin: 2rem 0 1.1rem 0;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    text-transform: uppercase;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, var(--gold), transparent);
    margin-left: 0.6rem;
}
.section-sub {
    font-family: 'Jost', sans-serif;
    font-size: 0.78rem;
    color: var(--cream-dim);
    margin: -0.7rem 0 1.1rem 0;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

/* ---------- Cards ---------- */
.card {
    border: 1px solid var(--gold);
    border-radius: var(--radius);
    padding: 1.6rem;
    background: var(--surface);
    color: var(--ink);
}
.card h2 {
    font-family: 'Cinzel', serif;
    font-weight: 600;
    letter-spacing: 0.04em;
    color: var(--gold-bright);
    text-transform: uppercase;
}

/* ---------- Movie tiles ---------- */
.movie-card {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: var(--radius);
    padding: 0.6rem 0.6rem 0.5rem;
    height: 100%;
    transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
.movie-card:hover {
    border-color: var(--gold);
    box-shadow: 0 0 0 1px var(--gold), 0 14px 30px rgba(0,0,0,0.5);
    transform: translateY(-4px);
}
.movie-card img {
    border-radius: 1px;
    filter: contrast(1.05) saturate(0.95);
    aspect-ratio: 2 / 3;
    object-fit: cover;
    width: 100%;
    height: auto;
}

.movie-title {
    font-family: 'Jost', sans-serif;
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--ink);
    line-height: 1.2rem;
    height: 2.4rem;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    text-overflow: ellipsis;
    margin-top: 10px;
    padding-top: 8px;
    border-top: 1px solid var(--gold);
}

.ticket-meta {
    font-family: 'Jost', sans-serif;
    font-size: 0.65rem;
    letter-spacing: 0.08em;
    color: var(--cream-dim);
    text-transform: uppercase;
    margin-top: 4px;
}

.small-muted {
    color: var(--cream-dim);
    font-size: 0.9rem;
}

.no-poster {
    height: 260px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 1px;
    color: var(--cream-dim);
    font-family: 'Jost', sans-serif;
    font-size: 0.75rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    background-color: var(--surface-2);
}

.bento-c0 .no-poster { background-color: var(--c0-soft); }
.bento-c1 .no-poster { background-color: var(--c1-soft); }
.bento-c2 .no-poster { background-color: var(--c2-soft); }
.bento-c3 .no-poster { background-color: var(--c3-soft); }
.bento-c4 .no-poster { background-color: var(--c4-soft); }

.bento-dot {
    display: inline-block;
    width: 6px;
    height: 6px;
    transform: rotate(45deg);
    margin-right: 7px;
}
.bento-c0 .bento-dot { background: var(--c0); }
.bento-c1 .bento-dot { background: var(--c1); }
.bento-c2 .bento-dot { background: var(--c2); }
.bento-c3 .bento-dot { background: var(--c3); }
.bento-c4 .bento-dot { background: var(--c4); }

/* ---------- Buttons ---------- */
.stButton > button {
    border-radius: var(--radius);
    border: 1px solid var(--gold);
    background: transparent;
    color: var(--gold-bright);
    font-family: 'Jost', sans-serif;
    font-weight: 500;
    font-size: 0.68rem;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    padding: 0.4rem 0.4rem;
    white-space: normal;
    line-height: 1.25;
    word-break: normal;
    transition: all 0.15s ease;
}
.stButton > button:hover {
    background: var(--gold);
    color: var(--black);
    border-color: var(--gold);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--black-2);
    border-right: 1px solid var(--gold);
}
section[data-testid="stSidebar"] * {
    color: var(--cream) !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    border: 1px solid var(--gold);
    color: var(--gold-bright) !important;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--gold);
    color: var(--black) !important;
}

/* Text input */
.stTextInput > div > div > input {
    border-radius: var(--radius);
    border: 1px solid var(--gold);
    background: var(--black-2);
    color: var(--gold-bright);
    padding: 0.6rem 1rem;
    font-family: 'Jost', sans-serif;
    letter-spacing: 0.02em;
}
.stTextInput > div > div > input::placeholder {
    color: var(--cream-dim);
}

/* Selectbox */
.stSelectbox > div > div {
    border-radius: var(--radius);
}

/* Badge */
.badge {
    display: inline-block;
    background: transparent;
    color: var(--gold-bright);
    font-family: 'Jost', sans-serif;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 0.22rem 0.65rem;
    border: 1px solid var(--gold);
    border-radius: var(--radius);
    margin-right: 0.4rem;
}
</style>
""",
    unsafe_allow_html=True,
)

# =============================
# STATE + ROUTING (single-file pages)
# =============================
if "view" not in st.session_state:
    st.session_state.view = "home"  # home | details
if "selected_tmdb_id" not in st.session_state:
    st.session_state.selected_tmdb_id = None

qp_view = st.query_params.get("view")
qp_id = st.query_params.get("id")
if qp_view in ("home", "details"):
    st.session_state.view = qp_view
if qp_id:
    try:
        st.session_state.selected_tmdb_id = int(qp_id)
        st.session_state.view = "details"
    except:
        pass


def goto_home():
    st.session_state.view = "home"
    st.query_params["view"] = "home"
    if "id" in st.query_params:
        del st.query_params["id"]
    st.rerun()


def goto_details(tmdb_id: int):
    st.session_state.view = "details"
    st.session_state.selected_tmdb_id = int(tmdb_id)
    st.query_params["view"] = "details"
    st.query_params["id"] = str(int(tmdb_id))
    st.rerun()


# =============================
# API HELPERS
# =============================
@st.cache_data(ttl=30)  # short cache for autocomplete
def api_get_json(path: str, params: dict | None = None):
    try:
        r = requests.get(f"{API_BASE}{path}", params=params, timeout=25)
        if r.status_code >= 400:
            return None, f"HTTP {r.status_code}: {r.text[:300]}"
        return r.json(), None
    except Exception as e:
        return None, f"Request failed: {e}"


BENTO_COLORS = 5  # number of accent color classes: bento-c0..bento-c4


def poster_grid(cards, cols=6, key_prefix="grid"):
    if not cards:
        st.info("No movies to show.")
        return

    per_row = max(cols, 2)
    idx = 0
    row = 0
    while idx < len(cards):
        # Bento pattern: first tile of the row is wider (featured), rest are regular.
        # Ratios are always based on the FULL row width (per_row slots), even if this
        # particular row has fewer cards — otherwise a short trailing row (e.g. only
        # 2 leftover cards) would stretch to fill the entire row width and look huge.
        row_cards = cards[idx: idx + per_row]
        ratios = [1.7] + [1] * (per_row - 1)
        colset = st.columns(ratios, gap="medium")

        for c in range(per_row):
            if c >= len(row_cards):
                continue  # leave this slot empty, keeps column widths consistent
            m = row_cards[c]
            title = m.get("title", "Untitled")
            poster = m.get("poster_url")
            tmdb_id = m.get("tmdb_id")
            color_class = f"bento-c{(idx + c) % BENTO_COLORS}"

            with colset[c]:
                st.markdown(f"<div class='movie-card {color_class}'>", unsafe_allow_html=True)
                if poster:
                    st.image(poster, use_column_width=True)
                else:
                    st.markdown(
                        "<div class='no-poster'>🎩 No Still Available</div>",
                        unsafe_allow_html=True,
                    )

                st.markdown(
                    f"<div class='movie-title'><span class='bento-dot'></span>{title}</div>"
                    f"<div class='ticket-meta'>No. {idx + c + 1}"
                    + (f" · {tmdb_id}" if tmdb_id else "")
                    + "</div>",
                    unsafe_allow_html=True,
                )

                if st.button("View details", key=f"{key_prefix}_{row}_{c}_{idx}_{tmdb_id}", use_container_width=True):
                    if tmdb_id:
                        goto_details(tmdb_id)
                st.markdown("</div>", unsafe_allow_html=True)
        idx += len(row_cards)
        row += 1


def to_cards_from_tfidf_items(tfidf_items):
    cards = []
    for x in tfidf_items or []:
        tmdb = x.get("tmdb") or {}
        if tmdb.get("tmdb_id"):
            cards.append(
                {
                    "tmdb_id": tmdb["tmdb_id"],
                    "title": tmdb.get("title") or x.get("title") or "Untitled",
                    "poster_url": tmdb.get("poster_url"),
                }
            )
    return cards


# =============================
# IMPORTANT: Robust TMDB search parsing
# Supports BOTH API shapes:
# 1) raw TMDB: {"results":[{id,title,poster_path,...}]}
# 2) list cards: [{tmdb_id,title,poster_url,...}]
# =============================
def parse_tmdb_search_to_cards(data, keyword: str, limit: int = 24):
    """
    Returns:
      suggestions: list[(label, tmdb_id)]
      cards: list[{tmdb_id,title,poster_url}]
    """
    keyword_l = keyword.strip().lower()

    # A) If API returns dict with 'results'
    if isinstance(data, dict) and "results" in data:
        raw = data.get("results") or []
        raw_items = []
        for m in raw:
            title = (m.get("title") or "").strip()
            tmdb_id = m.get("id")
            poster_path = m.get("poster_path")
            if not title or not tmdb_id:
                continue
            raw_items.append(
                {
                    "tmdb_id": int(tmdb_id),
                    "title": title,
                    "poster_url": f"{TMDB_IMG}{poster_path}" if poster_path else None,
                    "release_date": m.get("release_date", ""),
                }
            )

    # B) If API returns already as list
    elif isinstance(data, list):
        raw_items = []
        for m in data:
            # might be {tmdb_id,title,poster_url}
            tmdb_id = m.get("tmdb_id") or m.get("id")
            title = (m.get("title") or "").strip()
            poster_url = m.get("poster_url")
            if not title or not tmdb_id:
                continue
            raw_items.append(
                {
                    "tmdb_id": int(tmdb_id),
                    "title": title,
                    "poster_url": poster_url,
                    "release_date": m.get("release_date", ""),
                }
            )
    else:
        return [], []

    # Word-match filtering (contains)
    matched = [x for x in raw_items if keyword_l in x["title"].lower()]

    # If nothing matched, fallback to raw list (so never blank)
    final_list = matched if matched else raw_items

    # Suggestions = top 10 labels
    suggestions = []
    for x in final_list[:10]:
        year = (x.get("release_date") or "")[:4]
        label = f"{x['title']} ({year})" if year else x["title"]
        suggestions.append((label, x["tmdb_id"]))

    # Cards = top N
    cards = [
        {"tmdb_id": x["tmdb_id"], "title": x["title"], "poster_url": x["poster_url"]}
        for x in final_list[:limit]
    ]
    return suggestions, cards


# =============================
# SIDEBAR
# =============================
with st.sidebar:
    st.markdown("### 🎩 The Foyer")
    if st.button("🏛️  Home", use_container_width=True):
        goto_home()

    st.markdown("<hr style='margin:1.2rem 0; border-color: #3A3225 !important;'>", unsafe_allow_html=True)
    st.markdown("<div style='font-family:\"Jost\",sans-serif; font-weight:600; font-size:0.7rem; letter-spacing:0.1em; text-transform:uppercase; opacity:0.85; margin-bottom:0.6rem;'>Now Showing</div>", unsafe_allow_html=True)
    home_category = st.selectbox(
        "Category",
        ["trending", "popular", "top_rated", "now_playing", "upcoming"],
        index=0,
        label_visibility="collapsed",
    )
    grid_cols = st.slider("Seats per row", 4, 8, 6)

# =============================
# HEADER (marquee)
# =============================
st.markdown("<div class='marquee-box'>", unsafe_allow_html=True)
st.markdown("<div class='marquee-lights'></div>", unsafe_allow_html=True)
st.markdown("<div class='app-title'>The Gilded Reel</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='app-subtitle'>An Evening at the Pictures</div>",
    unsafe_allow_html=True,
)
st.markdown("<div class='marquee-lights'></div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ==========================================================
# VIEW: HOME
# ==========================================================
if st.session_state.view == "home":
    typed = st.text_input(
        "Search",
        placeholder="Search by title — try 'avenger', 'batman', 'love'...",
        label_visibility="collapsed",
    )

    st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)

    # SEARCH MODE (Autocomplete + word-match results)
    if typed.strip():
        if len(typed.strip()) < 2:
            st.caption("Type at least 2 characters for suggestions.")
        else:
            data, err = api_get_json("/tmdb/search", params={"query": typed.strip()})

            if err or data is None:
                st.error(f"Search failed: {err}")
            else:
                suggestions, cards = parse_tmdb_search_to_cards(
                    data, typed.strip(), limit=24
                )

                # Dropdown
                if suggestions:
                    labels = ["-- Select a movie --"] + [s[0] for s in suggestions]
                    selected = st.selectbox("Suggestions", labels, index=0)

                    if selected != "-- Select a movie --":
                        # map label -> id
                        label_to_id = {s[0]: s[1] for s in suggestions}
                        goto_details(label_to_id[selected])
                else:
                    st.info("No suggestions found. Try another keyword.")

                st.markdown(f"<div class='section-title'>Now Showing: \u201c{typed.strip()}\u201d</div>", unsafe_allow_html=True)
                poster_grid(cards, cols=grid_cols, key_prefix="search_results")

        st.stop()

    # HOME FEED MODE
    st.markdown(
        f"<div class='section-title'>{home_category.replace('_',' ').title()}</div>",
        unsafe_allow_html=True,
    )

    home_cards, err = api_get_json(
        "/home", params={"category": home_category, "limit": 24}
    )
    if err or not home_cards:
        st.error(f"Home feed failed: {err or 'Unknown error'}")
        st.stop()

    poster_grid(home_cards, cols=grid_cols, key_prefix="home_feed")

# ==========================================================
# VIEW: DETAILS
# ==========================================================
elif st.session_state.view == "details":
    tmdb_id = st.session_state.selected_tmdb_id
    if not tmdb_id:
        st.warning("No movie selected.")
        if st.button("← Back to Foyer"):
            goto_home()
        st.stop()

    # Top bar
    a, b = st.columns([4, 1])
    with a:
        st.markdown("<div class='section-title' style='margin-top:0;'>Feature Presentation</div>", unsafe_allow_html=True)
    with b:
        if st.button("← Back to Foyer", use_container_width=True):
            goto_home()

    # Details (your FastAPI safe route)
    data, err = api_get_json(f"/movie/id/{tmdb_id}")
    if err or not data:
        st.error(f"Could not load details: {err or 'Unknown error'}")
        st.stop()

    # Layout: Poster LEFT, Details RIGHT
    left, right = st.columns([1, 2.4], gap="large")

    with left:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        if data.get("poster_url"):
            st.image(data["poster_url"], use_column_width=True)
        else:
            st.markdown("<div class='no-poster'>🎩 No Still Available</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown(f"## {data.get('title','')}")
        release = data.get("release_date") or "-"
        genres = [g["name"] for g in data.get("genres", [])]

        st.markdown(
            f"<span class='badge'>{release}</span>"
            + "".join([f"<span class='badge'>{g}</span>" for g in genres]),
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
        st.markdown("**Synopsis**")
        st.write(data.get("overview") or "No synopsis available.")
        st.markdown("</div>", unsafe_allow_html=True)

    if data.get("backdrop_url"):
        st.markdown("<div class='section-title'>On Location</div>", unsafe_allow_html=True)
        st.image(data["backdrop_url"], use_column_width=True)

    st.markdown("<hr style='margin:1.8rem 0; border-color: #3A3225 !important;'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title' style='margin-top:0;'>Coming Attractions</div>", unsafe_allow_html=True)

    # Recommendations (TF-IDF + Genre) via your bundle endpoint
    title = (data.get("title") or "").strip()
    if title:
        bundle, err2 = api_get_json(
            "/movie/search",
            params={"query": title, "tfidf_top_n": 12, "genre_limit": 12},
        )

        if not err2 and bundle:
            st.markdown("<div class='section-title'>Similar Screenings</div>", unsafe_allow_html=True)
            st.markdown("<div class='section-sub'>Matched by plot &amp; themes (TF-IDF)</div>", unsafe_allow_html=True)
            poster_grid(
                to_cards_from_tfidf_items(bundle.get("tfidf_recommendations")),
                cols=grid_cols,
                key_prefix="details_tfidf",
            )

            st.markdown("<div class='section-title'>Also Playing</div>", unsafe_allow_html=True)
            st.markdown("<div class='section-sub'>Same genre, different feature</div>", unsafe_allow_html=True)
            poster_grid(
                bundle.get("genre_recommendations", []),
                cols=grid_cols,
                key_prefix="details_genre",
            )
        else:
            st.info("Showing genre-matched picks (fallback).")
            genre_only, err3 = api_get_json(
                "/recommend/genre", params={"tmdb_id": tmdb_id, "limit": 18}
            )
            if not err3 and genre_only:
                poster_grid(
                    genre_only, cols=grid_cols, key_prefix="details_genre_fallback"
                )
            else:
                st.warning("No recommendations available right now.")
    else:
        st.warning("No title available to compute recommendations.")