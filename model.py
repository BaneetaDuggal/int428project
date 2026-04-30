from transformers import pipeline

# Load pretrained fake news detection model
classifier = pipeline("text-classification", 
                      model="mrm8488/bert-tiny-finetuned-fake-news-detection")

def predict_news(text):
    text = text[:1000]

    result = classifier(text)[0]

    label = result['label']
    score = result['score']

    # Convert to your format
    if "FAKE" in label.upper():
        return 0, score
    else:
        return 1, score