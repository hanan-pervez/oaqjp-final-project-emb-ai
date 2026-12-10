"""Flask web server exposing the Emotion Detection endpoint."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

APP = Flask("Emotion Detector")


@APP.route("/")
def render_index_page():
    """Render the index HTML template for the web UI."""
    return render_template("index.html")


@APP.route("/emotionDetector")
def sent_analyzer():
    """Evaluate textToAnalyze query input and return formatted emotion output."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
