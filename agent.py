
CHANNEL_NAME = "M.A Film Fuse"

VIDEO_LANGUAGE = "Simple Hindi-Urdu"

CONTENT_TYPES = [
    "Upcoming Hollywood Movies",
    "Upcoming Bollywood Movies",
    "Top 10 Action Movies",
    "Top 10 Adventure Movies",
    "Upcoming Blockbusters",
]

def start_agent():
    print(f"{CHANNEL_NAME} AI Agent started!")
    print(f"Video language: {VIDEO_LANGUAGE}")
    print("Content topics:")
    for topic in CONTENT_TYPES:
        print(f"- {topic}")

if __name__ == "__main__":
    start_agent()
  
