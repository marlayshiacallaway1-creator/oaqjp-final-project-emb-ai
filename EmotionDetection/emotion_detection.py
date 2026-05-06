import requests
import json


def emotion_detector(text_to_analyze):
   url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
   headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
   input_json = { "raw_document": { "text": text_to_analyze } }
  
   response = requests.post(url, json=input_json, headers=headers)
  
   # Parsing the JSON response
   formatted_response = json.loads(response.text)
   emotions = formatted_response['emotionPredictions'][0]['emotion']
  
   # Extracting scores
   anger = emotions['anger']
   disgust = emotions['disgust']
   fear = emotions['fear']
   joy = emotions['joy']
   sadness = emotions['sadness']
  
   # Finding the dominant emotion
   emotion_dict = {'anger': anger, 'disgust': disgust, 'fear': fear, 'joy': joy, 'sadness': sadness}
   dominant_emotion = max(emotion_dict, key=emotion_dict.get)


   # The return statement must be aligned with the code above
   return {
       'anger': anger,
       'disgust': disgust,
       'fear': fear,
       'joy': joy,
       'sadness': sadness,
       'dominant_emotion': dominant_emotion
   }
