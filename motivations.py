import json
import os
import random
import urllib.request
from urllib.error import URLError

try:
    from config import SLACK_WEBHOOK_URL as _CONFIG_WEBHOOK
    os.environ.setdefault("SLACK_WEBHOOK_URL", _CONFIG_WEBHOOK)
except ImportError:
    pass

QUOTES = [
    # ⏰ Time management & saving time
    {"theme": "⏰ Time Management", "quote": "Time is the most valuable thing a man can spend. — Theophrastus"},
    {"theme": "⏰ Time Management", "quote": "The key is not spending time, but investing it. — Stephen R. Covey"},
    {"theme": "⏰ Time Management", "quote": "Either you run the day or the day runs you. — Jim Rohn"},
    {"theme": "⏰ Time Management", "quote": "Lost time is never found again. — Benjamin Franklin"},
    {"theme": "⏰ Time Management", "quote": "You may delay, but time will not. — Benjamin Franklin"},
    {"theme": "⏰ Time Management", "quote": "The bad news is time flies. The good news is you're the pilot. — Michael Altshuler"},

    # 💪 Working hard & discipline
    {"theme": "💪 Hard Work & Discipline", "quote": "Discipline is the bridge between goals and accomplishment. — Jim Rohn"},
    {"theme": "💪 Hard Work & Discipline", "quote": "There are no shortcuts to any place worth going. — Beverly Sills"},
    {"theme": "💪 Hard Work & Discipline", "quote": "The only way to do great work is to love what you do. — Steve Jobs"},
    {"theme": "💪 Hard Work & Discipline", "quote": "Hard work beats talent when talent doesn't work hard. — Tim Notke"},
    {"theme": "💪 Hard Work & Discipline", "quote": "Success is the sum of small efforts repeated day in and day out. — Robert Collier"},
    {"theme": "💪 Hard Work & Discipline", "quote": "We are what we repeatedly do. Excellence is not an act, but a habit. — Aristotle"},

    # 🔮 Thinking about the future & goals
    {"theme": "🔮 Future & Goals", "quote": "The best way to predict your future is to create it. — Abraham Lincoln"},
    {"theme": "🔮 Future & Goals", "quote": "A goal without a plan is just a wish. — Antoine de Saint-Exupéry"},
    {"theme": "🔮 Future & Goals", "quote": "Set your goals high, and don't stop till you get there. — Bo Jackson"},
    {"theme": "🔮 Future & Goals", "quote": "Your future is created by what you do today, not tomorrow. — Robert Kiyosaki"},
    {"theme": "🔮 Future & Goals", "quote": "Dream big and dare to fail. — Norman Vaughan"},
    {"theme": "🔮 Future & Goals", "quote": "Goals are dreams with deadlines. — Diana Scharf"},

    # 🧘 Being present & living in the moment
    {"theme": "🧘 Be Present", "quote": "The present moment is the only moment available to us, and it is the door to all moments. — Thich Nhat Hanh"},
    {"theme": "🧘 Be Present", "quote": "Be here now. — Ram Dass"},
    {"theme": "🧘 Be Present", "quote": "Wherever you are, be all there. — Jim Elliot"},
    {"theme": "🧘 Be Present", "quote": "Life is available only in the present moment. — Thich Nhat Hanh"},
    {"theme": "🧘 Be Present", "quote": "The secret of health for both mind and body is not to mourn for the past, nor to worry about the future, but to live the present moment wisely. — Buddha"},
    {"theme": "🧘 Be Present", "quote": "Realize deeply that the present moment is all you ever have. — Eckhart Tolle"},

    # 😊 Happiness & positivity
    {"theme": "😊 Happiness & Positivity", "quote": "Happiness is not something ready-made. It comes from your own actions. — Dalai Lama"},
    {"theme": "😊 Happiness & Positivity", "quote": "Keep your face to the sunshine and you cannot see a shadow. — Helen Keller"},
    {"theme": "😊 Happiness & Positivity", "quote": "The most wasted of days is one without laughter. — E.E. Cummings"},
    {"theme": "😊 Happiness & Positivity", "quote": "Positive anything is better than negative nothing. — Elbert Hubbard"},
    {"theme": "😊 Happiness & Positivity", "quote": "Happiness is a direction, not a place. — Sydney J. Harris"},
    {"theme": "😊 Happiness & Positivity", "quote": "The purpose of our lives is to be happy. — Dalai Lama"},

    # 🪞 Focus on yourself & self-growth
    {"theme": "🪞 Self-Growth", "quote": "Be yourself; everyone else is already taken. — Oscar Wilde"},
    {"theme": "🪞 Self-Growth", "quote": "The only person you are destined to become is the person you decide to be. — Ralph Waldo Emerson"},
    {"theme": "🪞 Self-Growth", "quote": "Invest in yourself. Your career is the engine of your wealth. — Paul Clitheroe"},
    {"theme": "🪞 Self-Growth", "quote": "Growth is the only evidence of life. — John Henry Newman"},
    {"theme": "🪞 Self-Growth", "quote": "You cannot dream yourself into a character; you must hammer and forge yourself one. — Henry David Thoreau"},
    {"theme": "🪞 Self-Growth", "quote": "The greatest investment you can make is in yourself. — Warren Buffett"},

    # 🧠 Stop overthinking & take action
    {"theme": "🧠 Stop Overthinking", "quote": "You don't have to be great to start, but you have to start to be great. — Zig Ziglar"},
    {"theme": "🧠 Stop Overthinking", "quote": "Done is better than perfect. — Sheryl Sandberg"},
    {"theme": "🧠 Stop Overthinking", "quote": "Stop overthinking. You can't control everything, just let it be. — Unknown"},
    {"theme": "🧠 Stop Overthinking", "quote": "An idea not coupled with action will never get any bigger than the brain cell it occupied. — Arnold Glasow"},
    {"theme": "🧠 Stop Overthinking", "quote": "The way to get started is to quit talking and begin doing. — Walt Disney"},
    {"theme": "🧠 Stop Overthinking", "quote": "Thinking will not overcome fear, but action will. — W. Clement Stone"},
]


def post_to_slack(webhook_url: str, quote: dict) -> None:
    message = {
        "text": f"*{quote['theme']}*\n\n_{quote['quote']}_"
    }
    data = json.dumps(message).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as response:
        if response.status != 200:
            raise ValueError(f"Slack returned HTTP {response.status}")


def main() -> None:
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook_url:
        raise EnvironmentError("SLACK_WEBHOOK_URL environment variable is not set.")

    quote = random.choice(QUOTES)
    print(f"Posting: {quote['theme']} — {quote['quote']}")

    try:
        post_to_slack(webhook_url, quote)
        print("Successfully posted to Slack.")
    except URLError as e:
        raise SystemExit(f"Failed to reach Slack: {e}")


if __name__ == "__main__":
    main()
