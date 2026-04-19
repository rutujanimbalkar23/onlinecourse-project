import requests
import json

def emotion_detector(text_to_analyse):
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyse
        }
    }

    try:
        response = requests.post(url, json=input_json, headers=headers, timeout=10)

        formatted_response = json.loads(response.text)
        emotions = formatted_response["emotionPredictions"][0]["emotion"]

        return emotions

    except Exception as e:
        return {
            "error": "API not reachable",
            "message": str(e),
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None
        }
        
if __name__ == "__main__":
    print("FILE IS RUNNING")

    result = emotion_detector("I am very happy today")

    print("Result:")
    print(result)