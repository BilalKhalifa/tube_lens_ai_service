from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    engagement = data.get("engagementRate", 0)
    avg_views = data.get("avgViews", 0)
    subscribers = data.get("subscribers", 0)

    insights = []

    # Engagement intelligence
    if engagement > 8:
        insights.append("Excellent audience engagement.")
    elif engagement > 4:
        insights.append("Good engagement. Room for improvement.")
    else:
        insights.append("Engagement is low. Improve thumbnails and CTA.")

    # Subscriber conversion intelligence
    if subscribers > 0:
        view_ratio = (avg_views / subscribers) * 100
        if view_ratio > 30:
            insights.append("Strong subscriber-to-view conversion.")
        else:
            insights.append("Content not fully reaching subscriber base.")

    return jsonify({
        "success": True,
        "insights": insights
    })


if __name__ == "__main__":
    app.run(port=8000, debug=True)
