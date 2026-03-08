from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

# 替换成你的豆包API Key
DOUBAO_API_KEY = "你的豆包API Key"
DOUBAO_API_URL = "https://open.doubao.com/api/v1/chat/completions"

@app.route('/api', methods=['POST'])
def tmall_ai_handler():
    try:
        tmall_request = request.get_json()
        user_question = tmall_request.get('request', {}).get('text', '你好')
        
        # 调用豆包API
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {DOUBAO_API_KEY}"
        }
        data = {
            "model": "doubao-pro",
            "messages": [{"role": "user", "content": user_question}],
            "temperature": 0.7,
            "max_tokens": 500
        }
        response = requests.post(DOUBAO_API_URL, headers=headers, json=data)
        doubao_answer = response.json().get('choices', [{}])[0].get('message', {}).get('content', '我没听清楚，请再说一遍')
        
        # 返回天猫精灵格式的响应
        return jsonify({
            "version": "1.0",
            "response": {
                "outputSpeech": {
                    "type": "PlainText",
                    "text": doubao_answer
                },
                "shouldEndSession": True
            }
        })
    except Exception as e:
        return jsonify({
            "version": "1.0",
            "response": {
                "outputSpeech": {
                    "type": "PlainText",
                    "text": f"抱歉，暂时无法回答你的问题：{str(e)}"
                },
                "shouldEndSession": True
            }
        })

if __name__ == '__main__':
    app.run()
