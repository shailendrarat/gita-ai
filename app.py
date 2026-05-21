#from ai_engine import generate_gita_guidance
from flask import Flask, render_template, request, jsonify
import json
import os
import random
from pathlib import Path

app = Flask(__name__)

# =========================================================
# PATH CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
SLOK_DIR = DATA_DIR / "slok"
CHAPTER_DIR = DATA_DIR / "chapter"

# =========================================================
# HELPER FUNCTIONS
# =========================================================


def load_json(filepath):
    """Load JSON safely."""

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return None


# =========================================================
# GET ALL CHAPTERS
# =========================================================


def get_all_chapters():

    chapters = []

    chapter_files = sorted(
        CHAPTER_DIR.glob("*.json"),
        key=lambda x: int(x.stem.split("_")[-1])
    )

    for chapter_file in chapter_files:

        chapter_data = load_json(chapter_file)

        if chapter_data:
            chapters.append(chapter_data)

    return chapters



# =========================================================
# GET SPECIFIC VERSE
# =========================================================


def get_verse(chapter, verse):
    filepath = SLOK_DIR / str(chapter) / f"{verse}.json"

    if filepath.exists():
        return load_json(filepath)

    return None


# =========================================================
# GET RANDOM VERSE

# =========================================================
# =========================================================
# GET RANDOM VERSE
# =========================================================

def get_random_verse():

    try:

        verse_files = list(
            SLOK_DIR.glob("*.json")
        )

        print("Total Verse Files:", len(verse_files))

        if not verse_files:

            return None

        random_file = random.choice(verse_files)

        print("Selected File:", random_file)

        verse = load_json(random_file)

        return verse

    except Exception as e:

        print("ERROR:", e)

        return None
# =========================================================
# GET RANDOM VERSE
# =========================================================
'''
/*def get_random_verse():

    try:

        random_chapter = random.randint(1, 18)

        print("Selected Chapter:", random_chapter)

        chapter_path = SLOK_DIR / str(random_chapter)

        print("Chapter Path:", chapter_path)

        if not chapter_path.exists():

            print("Chapter folder does not exist")

            return None

        verses = list(chapter_path.glob("*.json"))

        print("Total Verses Found:", len(verses))

        if not verses:

            print("No verse JSON files found")

            return None

        random_file = random.choice(verses)

        print("Selected Verse File:", random_file)

        verse = load_json(random_file)

        print("Verse Loaded Successfully")

        return verse

    except Exception as e:

        print("ERROR:", e)

        return None

*/'''
# =========================================================
# AI GUIDANCE MAPPING
# =========================================================


def get_guidance(user_problem):

    user_problem = user_problem.lower()

    guidance_map = {
        "fear": {
            "chapter": 2,
            "verse": 47,
            "message": "Krishna teaches that you should focus on action and not fear the result.",
            "theme": "Fear & Anxiety"
        },

        "stress": {
            "chapter": 6,
            "verse": 5,
            "message": "The mind can become your best friend when properly controlled.",
            "theme": "Mental Peace"
        },

        "anger": {
            "chapter": 2,
            "verse": 63,
            "message": "Anger leads to confusion and destruction of wisdom.",
            "theme": "Anger Management"
        },

        "confusion": {
            "chapter": 4,
            "verse": 39,
            "message": "Knowledge brings inner peace and removes confusion.",
            "theme": "Wisdom"
        },

        "failure": {
            "chapter": 2,
            "verse": 47,
            "message": "Your duty is to act sincerely without attachment to outcomes.",
            "theme": "Failure & Success"
        },

        "motivation": {
            "chapter": 3,
            "verse": 19,
            "message": "Perform your responsibilities with dedication and discipline.",
            "theme": "Motivation"
        },

        "depression": {
            "chapter": 6,
            "verse": 6,
            "message": "A disciplined mind becomes your greatest support.",
            "theme": "Inner Strength"
        },

        "career": {
            "chapter": 18,
            "verse": 45,
            "message": "Success comes from sincerely performing your natural duties.",
            "theme": "Career Guidance"
        }
    }

    for keyword in guidance_map:
        if keyword in user_problem:

            selected = guidance_map[keyword]

            verse = get_verse(
                selected["chapter"],
                selected["verse"]
            )

            return {
                "theme": selected["theme"],
                "message": selected["message"],
                "verse": verse
            }

    default_verse = get_verse(2, 47)

    return {
        "theme": "Life Guidance",
        "message": "Krishna teaches balance, action, and inner peace.",
        "verse": default_verse
    }


# =========================================================
# HOME PAGE
# =========================================================


@app.route("/")
def home():

    random_verse = get_random_verse()
    print("RANDOM VERSE:")
    print(random_verse)
    chapters = get_all_chapters()

    return render_template(
        "index.html",
        random_verse=random_verse,
        chapters=chapters
    )


# =========================================================
# SINGLE VERSE PAGE
# =========================================================


@app.route("/verse/<int:chapter>/<int:verse>")
def verse_page(chapter, verse):

    verse_data = get_verse(chapter, verse)

    if not verse_data:
        return "Verse not found", 404

    return render_template(
        "verse.html",
        verse=verse_data
    )


# =========================================================
# CHAPTER PAGE
# =========================================================

'''
@app.route("/chapter/<int:chapter_id>")
def chapter_page(chapter_id):

    #chapter_file = CHAPTER_DIR / f"{chapter_id}.json"
    chapter_file = CHAPTER_DIR / f"bhagavadgita_chapter_{chapter_id}.json"
    chapter_data = load_json(chapter_file)

    if not chapter_data:
        return "Chapter not found", 404

    verses = []

    chapter_slok_path = SLOK_DIR / str(chapter_id)

    if chapter_slok_path.exists():

        for verse_file in sorted(chapter_slok_path.glob("*.json")):

            verse_data = load_json(verse_file)

            if verse_data:
                verses.append(verse_data)

    return render_template(
        "chapter.html",
        chapter=chapter_data,
        verses=verses
    )
'''
@app.route("/chapter/<int:chapter_id>")
def chapter_page(chapter_id):

    # LOAD CHAPTER INFO

    chapter_file = CHAPTER_DIR / f"bhagavadgita_chapter_{chapter_id}.json"

    chapter_data = load_json(chapter_file)

    if not chapter_data:
        return "Chapter not found", 404

    # LOAD ALL VERSES

    verses = []

    verse_pattern = f"bhagavadgita_chapter_{chapter_id}_slok_*.json"

    print("SEARCH PATTERN:", verse_pattern)

    verse_files = sorted(
       SLOK_DIR.glob(verse_pattern),
       key=lambda x: int(x.stem.split("_")[-1])
    )
    print("FOUND FILES:", len(verse_files))

    for verse_file in verse_files:

        print("READING:", verse_file)

        verse_data = load_json(verse_file)

        if verse_data:
            verses.append(verse_data)

    print("TOTAL VERSES:", len(verses))

    return render_template(
        "chapter.html",
        chapter=chapter_data,
        verses=verses
    )



# =========================================================
# AI GUIDANCE API
# =========================================================

# =========================================================
# AI GUIDANCE API
# =========================================================

def find_related_verses(user_problem):

    user_problem = user_problem.lower()

    topic_keywords = {
        "stress": ["stress", "stressed", "tension", "anxiety", "anxious", "worry", "worried", "pressure", "mental pressure", "overthinking", "overthink", "burden", "restless", "panic", "tired mind", "disturbed", "unable to relax"],
        "anger": ["anger", "angry", "frustration", "frustrated", "irritation", "irritated", "rage", "hate", "hatred", "revenge", "temper", "annoyed", "jealous", "jealousy", "resentment"],
        "confusion": ["confusion", "confused", "doubt", "doubtful", "decision", "decide", "unclear", "lost", "direction", "choice", "which path", "what should i do", "unable to decide", "dilemma", "uncertain"],
        "career": ["career", "job", "work", "office", "business", "startup", "success", "failure", "promotion", "salary", "money", "future", "study", "studies", "exam", "interview", "profession", "goal", "growth", "competition", "hard work", "result", "target"],
        "relationship": ["relationship", "family", "parents", "mother", "father", "wife", "husband", "friend", "friendship", "love", "marriage", "children", "child", "son", "daughter", "brother", "sister", "partner", "trust", "breakup", "heartbreak", "conflict", "argument"],
        "fear": ["fear", "afraid", "scared", "insecure", "insecurity", "failure fear", "death", "loss", "negative thoughts", "danger", "uncertainty", "future fear", "fear of losing", "fear of failure"],
        "peace": ["peace", "calm", "calmness", "mind", "inner peace", "relax", "relaxed", "silence", "balance", "stable mind", "mental peace", "peaceful", "restless mind", "control mind"],
        "happiness": ["happiness", "happyness", "happy", "joy", "joyful", "contentment", "satisfaction", "positive", "cheerful", "pleasure", "smile", "how to be happy", "not happy", "unhappy", "sad to happy"],
        "duty": ["duty", "responsibility", "karma", "action", "discipline", "purpose", "right action", "work sincerely", "effort", "responsible", "commitment", "dedication"],
        "attachment": ["attachment", "attached", "expectation", "expectations", "desire", "result", "loss", "greed", "possessive", "obsession", "obsessed", "want", "craving", "dependency"],
        "meditation": ["meditation", "meditate", "dhyan", "dhyana", "focus", "concentration", "mind control", "yoga", "practice", "breathing", "sit", "silence", "how to meditate", "how should i do meditation", "spiritual practice"],
        "self_control": ["self control", "control mind", "control senses", "habit", "bad habit", "addiction", "discipline", "desire control", "lust", "food control", "sleep control", "mobile addiction", "distraction", "lazy", "laziness"],
        "devotion": ["devotion", "bhakti", "god", "gods", "krishna", "lord krishna", "faith", "prayer", "pray", "worship", "surrender", "trust god", "spiritual", "divine", "lord", "bhagwan", "ishwar", "paramatma", "supreme", "creator", "religion", "puja", "pooja"],
        "sadness": ["sad", "sadness", "depressed", "depression", "lonely", "alone", "hopeless", "cry", "crying", "pain", "hurt", "heartbroken", "broken", "low mood", "empty", "meaningless"],
        "confidence": ["confidence", "low confidence", "self doubt", "self-doubt", "weak", "motivation", "motivated", "courage", "strength", "believe in myself", "inferiority", "fearless", "brave"],
        "ethics": ["right wrong", "right or wrong", "ethics", "truth", "lie", "lying", "honesty", "cheating", "sin", "wrong action", "moral", "justice", "fair", "unfair", "good bad", "good or bad"],
        "ego": ["ego", "pride", "arrogance", "attitude", "insult", "respect", "disrespect", "humiliation", "show off", "superiority"],
        "death": ["death", "die", "dying", "loss of life", "someone died", "grief", "after death", "soul", "atma", "rebirth", "life and death"],
        "forgiveness": ["forgive", "forgiveness", "mistake", "guilt", "regret", "sorry", "apology", "blame", "forgiving others", "forgive myself"],
        "spiritual_growth": ["spiritual growth", "self realization", "self-realization", "moksha", "liberation", "enlightenment", "soul", "atma", "true self", "purpose of life", "meaning of life"]
    }

    topic_verses = {
        "stress": [(2, 14), (2, 47), (2, 48), (6, 5), (6, 26), (18, 66)],
        "anger": [(2, 62), (2, 63), (16, 21), (5, 23), (12, 13)],
        "confusion": [(2, 7), (4, 34), (10, 10), (18, 30), (18, 66)],
        "career": [(2, 47), (2, 48), (3, 19), (3, 30), (18, 46), (18, 47)],
        "relationship": [(12, 13), (12, 14), (12, 15), (2, 14), (6, 32)],
        "fear": [(2, 56), (4, 10), (16, 1), (18, 58), (18, 66)],
        "peace": [(2, 66), (2, 70), (5, 29), (6, 7), (6, 26), (12, 15)],
        "happiness": [(2, 55), (2, 66), (2, 70), (5, 21), (6, 20), (6, 21), (12, 15)],
        "duty": [(2, 47), (3, 8), (3, 19), (3, 35), (18, 46), (18, 47)],
        "attachment": [(2, 47), (2, 48), (2, 71), (3, 30), (5, 10), (12, 17)],
        "meditation": [(6, 10), (6, 11), (6, 12), (6, 13), (6, 14), (6, 15), (6, 26)],
        "self_control": [(2, 58), (2, 60), (2, 61), (3, 41), (5, 23), (6, 5), (6, 6)],
        "devotion": [(9, 22), (9, 26), (9, 34), (12, 6), (12, 7), (18, 65), (18, 66)],
        "sadness": [(2, 11), (2, 14), (2, 27), (2, 38), (6, 5), (18, 66)],
        "confidence": [(2, 3), (2, 37), (6, 5), (16, 1), (18, 58), (18, 66)],
        "ethics": [(3, 21), (16, 1), (16, 2), (16, 3), (16, 21), (16, 23), (18, 30)],
        "ego": [(3, 27), (12, 13), (13, 8), (16, 4), (18, 58)],
        "death": [(2, 13), (2, 20), (2, 22), (2, 27), (8, 5), (8, 6)],
        "forgiveness": [(12, 13), (16, 1), (16, 2), (16, 3), (18, 66)],
        "spiritual_growth": [(4, 34), (6, 20), (6, 21), (6, 22), (7, 19), (18, 54), (18, 66)]
    }

    matched_topics = []

    for topic, keywords in topic_keywords.items():
        for keyword in keywords:
            if keyword in user_problem:
                matched_topics.append(topic)
                break

    if not matched_topics:
        matched_topics = ["duty", "peace", "devotion", "confusion"]

    selected_refs = []

    for topic in matched_topics:
        selected_refs.extend(topic_verses.get(topic, []))

    selected_refs = list(dict.fromkeys(selected_refs))

    matched_verses = []

    for chapter, verse in selected_refs[:10]:
        verse_file = SLOK_DIR / f"bhagavadgita_chapter_{chapter}_slok_{verse}.json"
        verse_data = load_json(verse_file)

        if verse_data:
            matched_verses.append(verse_data)

    return matched_verses

def generate_local_guidance(user_problem, matched_verses):

    if not matched_verses:
        return "I could not find an exact verse, but the Bhagavad Gita teaches calm action, self-control, and faith during difficult situations."

    return (
        "Based on your question, these Bhagavad Gita verses may guide you. "
        "Read the Sanskrit verse, Hindi meaning, and English meaning below. "
        "Reflect calmly and try to apply the teaching in your situation."
    )

# =========================================================
# AI GUIDANCE API
# =========================================================

@app.route("/ask-gita", methods=["POST"])
def ask_gita():

    try:

        data = request.get_json()

        user_problem = data.get("problem", "").strip()

        if not user_problem:
            return jsonify({
                "success": False,
                "error": "Please enter your question."
            })

        matched_verses = find_related_verses(user_problem)

        #ai_answer = generate_gita_guidance(
        #    user_problem,
        #    matched_verses
        #)
        ai_answer = generate_local_guidance(user_problem, matched_verses)
        return jsonify({

            "success": True,

            "message": ai_answer,

            "verses": [
                {
                    "chapter": verse.get("chapter"),
                    "verse_number": verse.get("verse"),
                    "slok": verse.get("slok"),
                    "transliteration": verse.get("transliteration"),

                    "english":
                        verse.get("siva", {}).get("et")
                        or verse.get("purohit", {}).get("et")
                        or verse.get("gambir", {}).get("et")
                        or "",

                    "hindi":
                        verse.get("rams", {}).get("ht")
                        or verse.get("tej", {}).get("ht")
                        or verse.get("chinmay", {}).get("hc")
                        or ""
                }

                for verse in matched_verses
            ]

        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })
# =========================================================
# SEARCH VERSES
# =========================================================


@app.route("/search")
def search():

    query = request.args.get("q", "").lower()

    results = []

    if not query:
        return render_template(
            "search.html",
            query=query,
            results=[]
        )

    for chapter_folder in SLOK_DIR.iterdir():

        if chapter_folder.is_dir():

            for verse_file in chapter_folder.glob("*.json"):

                verse_data = load_json(verse_file)

                if not verse_data:
                    continue

                search_text = json.dumps(verse_data).lower()

                if query in search_text:

                    results.append(verse_data)

                    if len(results) >= 25:
                        break

    return render_template(
        "search.html",
        query=query,
        results=results
    )


# =========================================================
# HEALTH CHECK
# =========================================================


@app.route("/health")
def health_check():

    return {
        "status": "running",
        "project": "Gita AI",
        "chapters": 18
    }


# =========================================================
# ERROR HANDLERS
# =========================================================


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("500.html"), 500

#===========================================
#adsense policy pages
#==========================================
@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/privacy-policy")
def privacy_policy():
    return render_template("privacy.html")


@app.route("/terms-and-conditions")
def terms():
    return render_template("terms.html")


@app.route("/disclaimer")
def disclaimer():
    return render_template("disclaimer.html")


@app.route("/sitemap")
def sitemap():
    return render_template("sitemap.html")
# =========================================================
# MAIN
# =========================================================


if __name__ == "__main__":

    app.run(
        debug=True,
        port=5002
    )


