import praw
from textblob import TextBlob # Simple sentiment analyzer

# 1. Connect to Reddit (The "Handshake")
reddit = praw.Reddit(
    client_id="YOUR_ID_HERE",
    client_secret="YOUR_SECRET_HERE",
    user_agent="MyAIProject/0.1"
)

print("Listening for Real-Time Comments...")

# 2. Select the "Rooms" to listen to
subreddit = reddit.subreddit("artificial+LocalLLaMA+OpenAI+singularity")

# 3. The Infinite Loop (The "Stream")
# This line keeps the connection open forever
for comment in subreddit.stream.comments(skip_existing=True):
    
    # --- This is "What we do with the data" ---
    
    # A. Filter: Check for keywords
    if "Llama" in comment.body or "GPT" in comment.body:
        
        # B. Analyze: Get Sentiment
        analysis = TextBlob(comment.body)
        sentiment_score = analysis.sentiment.polarity # -1 (Bad) to +1 (Good)
        
        # C. Output: Print the insight
        print(f"User: {comment.author}")
        print(f"Said: {comment.body[:50]}...")
        print(f"Sentiment: {sentiment_score}")
        print("-" * 20)