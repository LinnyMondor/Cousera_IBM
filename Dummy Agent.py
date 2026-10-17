import os
from huggingface_hub import InferenceClient
try:
    from google.colab import userdata
    HF_TOKEN = userdata.get("HF_TOKEN")
except ImportError:
    HF_TOKEN = os.environ.get("HF_TOKEN")
#creating an inference client
client = InferenceClient(model="moonshotai/Kimi-K2.5", token=HF_TOKEN)
#sending a request to the model
output = client.chat.completions.create(
    messages=[
        {"role": "system", "content":"A rebel AI agent"},
        {"role": "user", "content": "What is the curent weather in egrton, njoro, nakuru, kenya?"},
        
    ],
    stream=False,
    max_tokens=1024,
    extra_body={'thinking': {'type': 'disabled'}},
)
print(output.choices[0].message.content)