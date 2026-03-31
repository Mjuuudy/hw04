import whisper

# 加载模型
model = whisper.load_model("small")

# 识别音频
result = model.transcribe("../audio/voice_clone.mp3", language="zh")

# 打印结果
print("识别结果：")
print(result["text"])